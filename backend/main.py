from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import os
import sqlite3
from dotenv import load_dotenv
from fastapi.middleware.cors import CORSMiddleware
import pickle
import json
import random
import numpy as np
import spacy
from sklearn.metrics.pairwise import cosine_similarity
from collections import defaultdict
import re
from bs4 import BeautifulSoup

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

app = FastAPI()

# ---- FIX CORS ----
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

DB_PATH = "chat.db"
conn = sqlite3.connect(DB_PATH, check_same_thread=False)
cur = conn.cursor()
cur.execute(
    "CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY AUTOINCREMENT, role TEXT NOT NULL, content TEXT NOT NULL, ts DATETIME DEFAULT CURRENT_TIMESTAMP)"
)
conn.commit()

# Conversation memory - stores last N messages per session
conversation_history = defaultdict(list)
MAX_HISTORY = 5

class MessageIn(BaseModel):
    text: str
    session_id: Optional[str] = "default"

class MessageOut(BaseModel):
    reply: str

def save_message(role: str, content: str):
    cur.execute("INSERT INTO messages (role, content) VALUES (?, ?)", (role, content))
    conn.commit()

# Load Spacy
nlp = spacy.load("en_core_web_sm")

# Load ML artifacts
with open("chat_model.pkl", "rb") as f:
    model = pickle.load(f)
with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)
with open("label_encoder.pkl", "rb") as f:
    label_encoder = pickle.load(f)

# Load combined intents
try:
    with open("combined_intents.json", "r") as f:
        intents = json.load(f)
except FileNotFoundError:
    with open("data/intents.json", "r") as f:
        intents = json.load(f)

def preprocess(text):
    doc = nlp(text)
    return " ".join([token.lemma_ for token in doc if not token.is_stop and not token.is_punct])

def extract_entities(text):
    doc = nlp(text)
    entities = [(ent.text, ent.label_) for ent in doc.ents]
    return entities

def detect_code_snippet(text):
    """Detect if message contains HTML code"""
    # Look for HTML tags
    html_pattern = r'<[^>]+>'
    matches = re.findall(html_pattern, text)
    return len(matches) > 0, matches

def explain_html_code(code_snippet):
    """Parse and explain HTML code"""
    try:
        # Clean up the code
        code = code_snippet.strip()
        
        # Parse with BeautifulSoup
        soup = BeautifulSoup(code, 'html.parser')
        
        # Get all tags
        all_tags = soup.find_all()
        
        if not all_tags:
            # Try to parse as fragment
            soup = BeautifulSoup(f"<div>{code}</div>", 'html.parser')
            all_tags = soup.find_all()
        
        explanation = "Here's what this code does:\n\n"
        
        # Analyze each tag
        tag_explanations = []
        for tag in all_tags:
            tag_name = tag.name
            tag_text = tag.get_text(strip=True)
            attrs = tag.attrs
            
            # Build explanation for this tag
            tag_exp = f"• <{tag_name}>"
            
            # Add tag description
            tag_descriptions = {
                'h1': 'Main heading (most important)',
                'h2': 'Subheading',
                'h3': 'Sub-subheading',
                'p': 'Paragraph',
                'div': 'Division/container',
                'span': 'Inline container',
                'a': 'Hyperlink',
                'img': 'Image',
                'table': 'Table',
                'tr': 'Table row',
                'td': 'Table cell',
                'th': 'Table header cell',
                'ul': 'Unordered list',
                'ol': 'Ordered list',
                'li': 'List item',
                'form': 'Form',
                'input': 'Input field',
                'button': 'Button',
                'select': 'Dropdown',
                'textarea': 'Multi-line text input',
                'nav': 'Navigation section',
                'header': 'Header section',
                'footer': 'Footer section',
                'article': 'Article content',
                'section': 'Section',
                'iframe': 'Inline frame (embeds another page)',
                'canvas': 'Drawing area for graphics',
                'video': 'Video player',
                'audio': 'Audio player'
            }
            
            if tag_name in tag_descriptions:
                tag_exp += f" - {tag_descriptions[tag_name]}"
            
            # Add attributes if any
            if attrs:
                attr_list = []
                for key, value in attrs.items():
                    if isinstance(value, list):
                        value = ' '.join(value)
                    attr_list.append(f"{key}='{value}'")
                tag_exp += f"\n  Attributes: {', '.join(attr_list)}"
            
            # Add text content if any
            if tag_text and len(tag_text) < 50:
                tag_exp += f"\n  Content: '{tag_text}'"
            
            tag_explanations.append(tag_exp)
        
        # Remove duplicates while preserving order
        seen = set()
        unique_explanations = []
        for exp in tag_explanations:
            if exp not in seen:
                seen.add(exp)
                unique_explanations.append(exp)
        
        explanation += "\n".join(unique_explanations[:10])  # Limit to 10 tags
        
        # Add overall summary
        if len(all_tags) > 0:
            explanation += f"\n\nThis code contains {len(all_tags)} HTML element(s)."
        
        return explanation
        
    except Exception as e:
        return f"I can see HTML code, but had trouble parsing it. The code appears to contain HTML tags. Could you verify the syntax?"

def get_conversation_context(session_id):
    """Get recent conversation history for context"""
    history = conversation_history[session_id]
    if not history:
        return ""
    # Return last few messages as context
    context_parts = []
    for msg in history[-3:]:  # Last 3 messages
        context_parts.append(f"{msg['role']}: {msg['text']}")
    return " ".join(context_parts)

def resolve_pronouns(text, context):
    """Simple pronoun resolution using context"""
    doc = nlp(text)
    context_doc = nlp(context)
    
    # Extract nouns from context
    context_nouns = [token.text for token in context_doc if token.pos_ == "NOUN"]
    
    # If query has pronouns and context has nouns, append context nouns to help
    has_pronouns = any(token.pos_ == "PRON" for token in doc)
    if has_pronouns and context_nouns:
        # Add most recent noun from context
        return f"{text} {context_nouns[-1]}"
    return text

def semantic_search_fallback(query, top_k=3):
    """When confidence is low, search through all intents semantically"""
    query_processed = preprocess(query)
    query_vec = vectorizer.transform([query_processed])
    
    # Get all training patterns and their tags
    all_patterns = []
    pattern_to_intent = {}
    
    for intent in intents["intents"]:
        for pattern in intent.get("patterns", []):
            processed = preprocess(pattern)
            all_patterns.append(processed)
            pattern_to_intent[processed] = intent
    
    if not all_patterns:
        return None
    
    # Vectorize all patterns
    pattern_vecs = vectorizer.transform(all_patterns)
    
    # Compute cosine similarity
    similarities = cosine_similarity(query_vec, pattern_vecs)[0]
    
    # Get top matches
    top_indices = similarities.argsort()[-top_k:][::-1]
    
    if similarities[top_indices[0]] > 0.3:  # Threshold for semantic match
        best_pattern = all_patterns[top_indices[0]]
        matched_intent = pattern_to_intent[best_pattern]
        return random.choice(matched_intent["responses"])
    
    return None

def intelligent_predict(text, session_id):
    """Enhanced prediction with context awareness and reasoning"""
    
    # FIRST: Check if message contains code to explain
    has_code, code_matches = detect_code_snippet(text)
    if has_code:
        # Extract the full code snippet from the message
        # Look for common patterns like "explain this: <code>" or just "<code>"
        code_snippet = text
        
        # Try to extract just the code part
        code_start = text.find('<')
        if code_start != -1:
            code_snippet = text[code_start:]
        
        explanation = explain_html_code(code_snippet)
        return explanation
    
    # Get conversation context
    context = get_conversation_context(session_id)
    
    # Resolve pronouns using context
    enhanced_text = resolve_pronouns(text, context) if context else text
    
    # Preprocess
    processed_text = preprocess(enhanced_text)
    
    # Vectorize input
    X = vectorizer.transform([processed_text])
    
    # Predict
    probs = model.predict_proba(X)[0]
    max_idx = np.argmax(probs)
    confidence = probs[max_idx]
    
    # If confidence is reasonable, use model prediction
    if confidence >= 0.4:
        tag = label_encoder.inverse_transform([max_idx])[0]
        
        # Find response
        for intent in intents["intents"]:
            if intent["tag"] == tag:
                response = random.choice(intent["responses"])
                
                # Entity extraction for enrichment
                entities = extract_entities(text)
                if entities and tag in ["help", "greeting"]:
                    response += f"\n(I noticed: {', '.join([e[0] for e in entities])})"
                
                return response
    
    # Low confidence - try semantic search
    semantic_result = semantic_search_fallback(text)
    if semantic_result:
        return semantic_result
    
    # Extract key concepts and try to help
    doc = nlp(text)
    key_words = [token.text for token in doc if token.pos_ in ["NOUN", "VERB"] and not token.is_stop]
    
    if key_words:
        return f"I understand you're asking about {', '.join(key_words[:3])}. Could you rephrase your question? I know about HTML, orders, shipping, and customer service topics."
    
    return "I'm not sure I understand. Can you rephrase? I can help with HTML, orders, shipping addresses, and more."

@app.post("/chat", response_model=MessageOut)
async def chat(msg: MessageIn):
    user_text = msg.text.strip()
    if not user_text:
        raise HTTPException(status_code=400, detail="Empty message")

    session_id = msg.session_id
    
    # Add to conversation history
    conversation_history[session_id].append({"role": "user", "text": user_text})
    if len(conversation_history[session_id]) > MAX_HISTORY:
        conversation_history[session_id].pop(0)
    
    save_message("user", user_text)

    # Intelligent inference with context
    reply = intelligent_predict(user_text, session_id)
    
    # Add bot response to history
    conversation_history[session_id].append({"role": "assistant", "text": reply})
    if len(conversation_history[session_id]) > MAX_HISTORY:
        conversation_history[session_id].pop(0)

    save_message("assistant", reply)

    return {"reply": reply}

@app.get("/history")
async def history():
    cur.execute("SELECT id, role, content, ts FROM messages ORDER BY id DESC LIMIT 100")
    rows = cur.fetchall()
    return [{"id": r[0], "role": r[1], "content": r[2], "ts": r[3]} for r in rows]

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)

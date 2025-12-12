import json
import pickle
import glob
import os
import numpy as np
import spacy
import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import LabelEncoder

# Load Spacy
nlp = spacy.load("en_core_web_sm")

def preprocess(text):
    doc = nlp(str(text))
    # Lemmatize and remove stop words/punctuation
    return " ".join([token.lemma_ for token in doc if not token.is_stop and not token.is_punct])

def train():
    patterns = []
    tags = []
    all_intents = []
    
    # 1. Load JSON files
    json_files = glob.glob("data/*.json")
    print(f"Found JSON training files: {json_files}")

    for file_path in json_files:
        with open(file_path, "r") as f:
            data = json.load(f)
            for intent in data["intents"]:
                all_intents.append(intent)
                for pattern in intent["patterns"]:
                    processed_pattern = preprocess(pattern)
                    # OVERSAMPLING: Repeat small datasets (like HTML) to balance against 8000+ CSV lines
                    # This ensures the model pays attention to these few examples
                    for _ in range(50): 
                        patterns.append(processed_pattern)
                        tags.append(intent["tag"])
    
    # 2. Load CSV files (recursive search in data/)
    csv_files = glob.glob("data/**/*.csv", recursive=True)
    print(f"Found CSV training files: {csv_files}")
    
    for file_path in csv_files:
        try:
            df = pd.read_csv(file_path)
            # Check if required columns exist
            if "utterance" in df.columns and "intent" in df.columns:
                print(f"Processing {file_path}...")
                
                for _, row in df.iterrows():
                    text = row["utterance"]
                    intent_tag = row["intent"]
                    
                    processed_pattern = preprocess(text)
                    patterns.append(processed_pattern)
                    tags.append(intent_tag)
                    
                    # Add to all_intents for reference (generating a dummy response for new tags)
                    # Check if tag already exists in all_intents to avoid duplicates
                    existing_tags = [i["tag"] for i in all_intents]
                    if intent_tag not in existing_tags:
                        all_intents.append({
                            "tag": intent_tag,
                            "patterns": [], # We don't store all patterns here to save space in JSON
                            "responses": [f"I can help you with {intent_tag.replace('_', ' ')}."] 
                        })
            else:
                print(f"Skipping {file_path}: missing 'utterance' or 'intent' columns")
        except Exception as e:
            print(f"Error reading {file_path}: {e}")

    print(f"Total training samples: {len(patterns)}")

    # Vectorize text
    vectorizer = CountVectorizer()
    X = vectorizer.fit_transform(patterns)

    # Encode labels
    label_encoder = LabelEncoder()
    y = label_encoder.fit_transform(tags)

    # Train model
    # LogisticRegression is robust for text and handles imbalance via class_weight
    clf = LogisticRegression(class_weight='balanced', max_iter=1000, random_state=42)
    clf.fit(X, y)
    
    print(f"Model classes: {len(label_encoder.classes_)}")
    print(f"Training score: {clf.score(X, y)}")

    # Save artifacts
    with open("chat_model.pkl", "wb") as f:
        pickle.dump(clf, f)
    
    with open("vectorizer.pkl", "wb") as f:
        pickle.dump(vectorizer, f)
        
    with open("label_encoder.pkl", "wb") as f:
        pickle.dump(label_encoder, f)
        
    # Save combined intents for inference reference
    with open("combined_intents.json", "w") as f:
        json.dump({"intents": all_intents}, f)

    print("Training complete. Model and combined intents saved.")

if __name__ == "__main__":
    train()

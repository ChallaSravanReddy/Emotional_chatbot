import pickle
import json
import numpy as np
import spacy

# Load Spacy
nlp = spacy.load("en_core_web_sm")

# Load ML artifacts
with open("chat_model.pkl", "rb") as f:
    model = pickle.load(f)
with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)
with open("label_encoder.pkl", "rb") as f:
    label_encoder = pickle.load(f)

def preprocess(text):
    doc = nlp(str(text))
    return " ".join([token.lemma_ for token in doc if not token.is_stop and not token.is_punct])

def debug_predict(text):
    print(f"--- Debugging: '{text}' ---")
    processed = preprocess(text)
    print(f"Processed: '{processed}'")
    
    X = vectorizer.transform([processed])
    print(f"Vector non-zero count: {X.nnz}")
    
    probs = model.predict_proba(X)[0]
    max_idx = np.argmax(probs)
    confidence = probs[max_idx]
    tag = label_encoder.inverse_transform([max_idx])[0]
    
    print(f"Predicted Tag: {tag}")
    print(f"Confidence: {confidence:.4f}")
    
    # Show top 3 predictions
    top3_indices = probs.argsort()[-3:][::-1]
    print("Top 3 Predictions:")
    for idx in top3_indices:
        t = label_encoder.inverse_transform([idx])[0]
        p = probs[idx]
        print(f"  - {t}: {p:.4f}")
    print("\n")

if __name__ == "__main__":
    debug_predict("what is html ?")
    debug_predict("How to create a table?")
    debug_predict("I want to cancel my order")

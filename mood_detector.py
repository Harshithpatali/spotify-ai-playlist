from transformers import pipeline

# Load emotion analysis model
# This model can detect moods like joy, sadness, anger, fear, love, etc.
emotion_classifier = pipeline("text-classification", model="j-hartmann/emotion-english-distilroberta-base", top_k=None)

def detect_mood(text: str):
    """
    Analyze mood/emotion from text input.
    Returns a dominant mood and confidence score.
    """
    if not text or len(text.strip()) == 0:
        return None, 0.0

    results = emotion_classifier(text)
    # Get the top-scoring emotion
    top_emotion = max(results[0], key=lambda x: x["score"])
    return top_emotion["label"], round(top_emotion["score"], 2)

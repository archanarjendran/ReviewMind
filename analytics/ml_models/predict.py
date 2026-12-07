
import os
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'sentiment_model.pkl')

model = joblib.load(MODEL_PATH)

def predict_sentiment(review):
    prediction = model.predict([review])[0]
    probabilities = model.predict_proba([review])[0]

    confidence = max(probabilities) * 100

    return prediction, confidence


print("\n========== REVIEWMIND MODEL CHECK ==========\n")

test_reviews = [
    "I absolutely love this product. It is amazing!",
    "This product is terrible. I hate it.",
    "The product is okay and works as expected.",
    "Excellent quality and fantastic service!",
    "Very poor quality and disappointing experience.",
    "Nothing special. It is an average product."
]

for review in test_reviews:
    sentiment, confidence = predict_sentiment(review)

    print("Review:", review)
    print("Prediction:", sentiment.upper())
    print(f"Confidence: {confidence:.2f}%")
    print("--------------------------------------------")


import os
import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

# File paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(BASE_DIR, 'training_data.csv')
MODEL_PATH = os.path.join(BASE_DIR, 'sentiment_model.pkl')


# Load dataset and trained model
data = pd.read_csv(DATASET_PATH)
model = joblib.load(MODEL_PATH)

X = data['review']
y = data['sentiment']


# Use the same split settings as training
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)


# Evaluate model
predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

precision = precision_score(
    y_test, predictions, average='weighted', zero_division=0
)

recall = recall_score(
    y_test, predictions, average='weighted', zero_division=0
)

f1 = f1_score(
    y_test, predictions, average='weighted', zero_division=0
)


# Display results
print("\n========== REVIEWMIND MODEL PERFORMANCE ==========")

print(f"\nAccuracy:  {accuracy * 100:.2f}%")
print(f"Precision: {precision * 100:.2f}%")
print(f"Recall:    {recall * 100:.2f}%")
print(f"F1-Score:  {f1 * 100:.2f}%")


print("\n========== CLASSIFICATION REPORT ==========")

print(
    classification_report(
        y_test,
        predictions,
        zero_division=0
    )
)


print("\n========== CONFUSION MATRIX ==========")

labels = ['negative', 'neutral', 'positive']

matrix = confusion_matrix(
    y_test,
    predictions,
    labels=labels
)

print(pd.DataFrame(
    matrix,
    index=labels,
    columns=labels
))


print("\nModel evaluation completed!")

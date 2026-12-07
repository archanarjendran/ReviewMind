
import os
import joblib
import pandas as pd

from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    classification_report
)


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATASET_PATH = os.path.join(
    BASE_DIR, 'ml_models', 'training_data.csv'
)

MODEL_PATH = os.path.join(
    BASE_DIR, 'ml_models', 'sentiment_model.pkl'
)


@login_required
def model_performance(request):

    data = pd.read_csv(DATASET_PATH)
    model = joblib.load(MODEL_PATH)

    X = data['review']
    y = data['sentiment']

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    precision = precision_score(
        y_test, predictions,
        average='weighted',
        zero_division=0
    )

    recall = recall_score(
        y_test, predictions,
        average='weighted',
        zero_division=0
    )

    f1 = f1_score(
        y_test, predictions,
        average='weighted',
        zero_division=0
    )

    labels = ['negative', 'neutral', 'positive']

    report = classification_report(
        y_test,
        predictions,
        labels=labels,
        output_dict=True,
        zero_division=0
    )

    # Prepare classification report for HTML
    classification_rows = []

    for label in labels:
        classification_rows.append({
            'sentiment': label,
            'precision': round(report[label]['precision'] * 100, 2),
            'recall': round(report[label]['recall'] * 100, 2),
            'f1_score': round(report[label]['f1-score'] * 100, 2),
            'support': report[label]['support']
        })

    # Confusion matrix
    matrix = confusion_matrix(
        y_test,
        predictions,
        labels=labels
    )

    confusion_data = []

    for index, label in enumerate(labels):
        confusion_data.append({
            'label': label.capitalize(),
            'values': matrix[index].tolist()
        })

    context = {
        'accuracy': round(accuracy * 100, 2),
        'precision': round(precision * 100, 2),
        'recall': round(recall * 100, 2),
        'f1_score': round(f1 * 100, 2),
        'classification_rows': classification_rows,
        'confusion_data': confusion_data,
        'test_count': len(y_test),
    }

    return render(
        request,
        'analytics/model_performance.html',
        context
    )

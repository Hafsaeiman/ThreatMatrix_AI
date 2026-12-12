"""Metrics, model comparison and risk scoring."""
import numpy as np
import pandas as pd
from sklearn.metrics import (accuracy_score, classification_report, confusion_matrix,
                             f1_score, precision_score, recall_score)


def weighted_metrics(y_true, y_pred):
    """Accuracy and weighted precision / recall / F1."""
    return {
        "Accuracy": accuracy_score(y_true, y_pred),
        "Precision": precision_score(y_true, y_pred, average="weighted", zero_division=0),
        "Recall": recall_score(y_true, y_pred, average="weighted", zero_division=0),
        "F1 Score": f1_score(y_true, y_pred, average="weighted", zero_division=0),
        "Macro F1": f1_score(y_true, y_pred, average="macro", zero_division=0),
    }


def compare_models(fitted_models, X_val, y_val):
    """Score fitted models on the validation set; returns a table sorted by weighted F1."""
    rows = [{"Model": name, **weighted_metrics(y_val, model.predict(X_val))}
            for name, model in fitted_models.items()]
    return pd.DataFrame(rows).sort_values("F1 Score", ascending=False).reset_index(drop=True)


def print_report(y_true, y_pred, class_names):
    """Print per-class results and return the confusion matrix."""
    labels = np.arange(len(class_names))
    print(classification_report(y_true, y_pred, labels=labels, target_names=class_names, zero_division=0))
    return confusion_matrix(y_true, y_pred, labels=labels)


def risk_scores(model, X, normal_class):
    """Risk score 0-100 = total probability of every non-benign class."""
    proba = model.predict_proba(X)
    attack_cols = [i for i in range(proba.shape[1]) if i != normal_class]
    return proba[:, attack_cols].sum(axis=1) * 100


def risk_level(score):
    """Low under 30, Medium under 70, High from 70."""
    if score < 30:
        return "Low"
    if score < 70:
        return "Medium"
    return "High"

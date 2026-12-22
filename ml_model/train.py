
"""
TRINETRA-AI - Safety ML Model Training & Evaluation
5 classes including Heart Rate
"""

import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import joblib

from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

MODEL_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_FILE = os.path.join(MODEL_DIR, "safety_model.joblib")
METADATA_FILE = os.path.join(MODEL_DIR, "model_metadata.json")

CLASS_NAMES = {
    0: "SAFE",
    1: "VOICE_DISTRESS",
    2: "HIGH_HEART_RATE",
    3: "GEOFENCE_BREACH",
    4: "CRITICAL_EMERGENCY"
}

FEATURES = [
    "profile",
    "heart_rate",
    "voice_status",
    "geofence_status"
]

LABELS = sorted(CLASS_NAMES)
TARGET_NAMES = [CLASS_NAMES[i] for i in LABELS]



def generate_synthetic_dataset(num_samples=6000, random_seed=42):
    rng = np.random.default_rng(random_seed)
    data = []

    for _ in range(num_samples):
        profile = int(rng.choice([0, 1]))

        scenario = rng.choice(
            [
                "safe",
                "voice_distress",
                "heart_rate",
                "geofence",
                "critical_hr_voice",
                "critical_hr_geofence",
                "critical_voice_geofence",
                "critical_all"
            ],
            p=[0.30, 0.15, 0.15, 0.10,
               0.10, 0.08, 0.07, 0.05]
        )

        hr = int(rng.integers(60, 101))
        voice = 0
        geofence = 0

        if scenario == "safe":
            label = 0

        elif scenario == "voice_distress":
            voice = 2
            label = 1

        elif scenario == "heart_rate":
            hr = int(rng.choice(
                list(range(35, 50)) +
                list(range(121, 181))
            ))
            label = 2

        elif scenario == "geofence":
            geofence = 1
            label = 3

        elif scenario == "critical_hr_voice":
            hr = int(rng.choice(
                list(range(35, 50)) +
                list(range(121, 181))
            ))
            voice = 2
            label = 4

        elif scenario == "critical_hr_geofence":
            hr = int(rng.choice(
                list(range(35, 50)) +
                list(range(121, 181))
            ))
            geofence = 1
            label = 4

        elif scenario == "critical_voice_geofence":
            voice = 2
            geofence = 1
            label = 4

        elif scenario == "critical_all":
            hr = int(rng.integers(125, 181))
            voice = 2
            geofence = 1
            label = 4

        data.append({
            "profile": profile,
            "heart_rate": hr,
            "voice_status": voice,
            "geofence_status": geofence,
            "label": label
        })

    return pd.DataFrame(data)

def train_and_export():

    print("=" * 65)
    print("TRINETRA-AI - ML PERFORMANCE EVALUATION")
    print("=" * 65)

    df = generate_synthetic_dataset()

    X = df[FEATURES]
    y = df["label"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print("\nDataset Size:", len(df))
    print("Training Samples:", len(X_train))
    print("Testing Samples:", len(X_test))

    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        min_samples_split=4,
        random_state=42,
        class_weight="balanced"
    )

    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)

    accuracy = accuracy_score(y_test, y_pred)
    precision = precision_score(
        y_test, y_pred, average="weighted",
        zero_division=0
    )
    recall = recall_score(
        y_test, y_pred, average="weighted",
        zero_division=0
    )
    f1 = f1_score(
        y_test, y_pred, average="weighted",
        zero_division=0
    )

    macro_precision = precision_score(
        y_test, y_pred, average="macro",
        zero_division=0
    )
    macro_recall = recall_score(
        y_test, y_pred, average="macro",
        zero_division=0
    )
    macro_f1 = f1_score(
        y_test, y_pred, average="macro",
        zero_division=0
    )

    print("\n========== OVERALL RESULTS ==========")
    print(f"Accuracy           : {accuracy * 100:.2f}%")
    print(f"Weighted Precision : {precision * 100:.2f}%")
    print(f"Weighted Recall    : {recall * 100:.2f}%")
    print(f"Weighted F1-Score  : {f1 * 100:.2f}%")
    print(f"Macro Precision    : {macro_precision * 100:.2f}%")
    print(f"Macro Recall       : {macro_recall * 100:.2f}%")
    print(f"Macro F1-Score     : {macro_f1 * 100:.2f}%")

    print("\n========== CLASSIFICATION REPORT ==========")

    print(classification_report(
        y_test,
        y_pred,
        labels=LABELS,
        target_names=TARGET_NAMES,
        zero_division=0
    ))

    # Confusion Matrix
    cm = confusion_matrix(
        y_test, y_pred, labels=LABELS
    )

    fig, ax = plt.subplots(figsize=(10, 7))

    disp = ConfusionMatrixDisplay(
        confusion_matrix=cm,
        display_labels=TARGET_NAMES
    )

    disp.plot(
        ax=ax,
        cmap="Blues",
        values_format="d",
        xticks_rotation=35,
        colorbar=False
    )

    ax.set_title(
        "TRINETRA-AI - Confusion Matrix (Synthetic Test Data)"
    )

    plt.tight_layout()

    cm_path = os.path.join(
        MODEL_DIR, "confusion_matrix.png"
    )
    plt.savefig(cm_path, dpi=300)
    plt.close(fig)

    # Performance Metrics Graph
    metric_names = [
        "Accuracy",
        "Precision",
        "Recall",
        "F1-Score"
    ]

    metric_values = [
        accuracy * 100,
        precision * 100,
        recall * 100,
        f1 * 100
    ]

    fig, ax = plt.subplots(figsize=(9, 5))

    bars = ax.bar(
        metric_names,
        metric_values,
        color=["#604B86", "#8870AE", "#A38BC4", "#C1A8DA"]
    )

    ax.set_ylim(0, 105)
    ax.set_ylabel("Percentage (%)")
    ax.set_title(
        "TRINETRA-AI - ML Performance (Synthetic Test Data)"
    )

    for bar, value in zip(bars, metric_values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            value + 1,
            f"{value:.2f}%",
            ha="center"
        )

    plt.tight_layout()

    graph_path = os.path.join(
        MODEL_DIR, "performance_metrics.png"
    )
    plt.savefig(graph_path, dpi=300)
    plt.close(fig)

    # Save testing predictions
    results = X_test.copy()
    results["actual_label"] = y_test.to_numpy()
    results["predicted_label"] = y_pred

    results["actual_class"] = results[
        "actual_label"
    ].map(CLASS_NAMES)

    results["predicted_class"] = results[
        "predicted_label"
    ].map(CLASS_NAMES)

    results.to_csv(
        os.path.join(MODEL_DIR, "test_predictions.csv"),
        index=False
    )

    # Save trained model
    joblib.dump(model, MODEL_FILE)

    metadata = {
        "model_type": "RandomForestClassifier",
        "num_classes": len(CLASS_NAMES),
        "classes": CLASS_NAMES,
        "features": FEATURES,
        "accuracy": float(accuracy),
        "precision": float(precision),
        "recall": float(recall),
        "f1_score": float(f1),
        "macro_precision": float(macro_precision),
        "macro_recall": float(macro_recall),
        "macro_f1_score": float(macro_f1),
        "evaluation_dataset": "synthetic",
        "test_samples": len(X_test),
        "voice_alert_trigger": "VOICE_DISTRESS",
        "voice_keywords": [
            "help me", "distress", "scream",
            "bachao", "emergency", "panic"
        ]
    }

    with open(METADATA_FILE, "w", encoding="utf-8") as f:
        json.dump(metadata, f, indent=2)

    print("\n========== FILES SAVED ==========")
    print("Model:", MODEL_FILE)
    print("Metadata:", METADATA_FILE)
    print("Confusion Matrix:", cm_path)
    print("Performance Graph:", graph_path)
    print("Testing Predictions: test_predictions.csv")

    print("\nTraining and evaluation completed!")


if __name__ == "__main__":
    train_and_export()

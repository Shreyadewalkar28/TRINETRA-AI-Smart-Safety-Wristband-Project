
import os
import numpy as np
import pandas as pd
import joblib
import matplotlib.pyplot as plt

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
    ConfusionMatrixDisplay
)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(BASE_DIR, "safety_model.joblib")

model = joblib.load(MODEL_PATH)

CLASS_NAMES = [
    "SAFE",
    "VOICE_DISTRESS",
    "HIGH_HEART_RATE",
    "GEOFENCE_BREACH",
    "CRITICAL_EMERGENCY"
]

# profile: 0=child, 1=woman
# voice_status: 0=normal, 2=distress
# geofence_status: 0=inside, 1=outside
#
# Each row:
# profile, heart_rate, voice_status, geofence_status, expected_label
#
# Expected labels follow this evaluation policy:
# Multiple simultaneous triggers = CRITICAL_EMERGENCY
# One trigger = its corresponding class
# No trigger = SAFE
#
# These are illustrative software scenarios, not measured
# real-world cases. They must not be used as clinical HR rules.

test_cases = [
    # SAFE
    (0, 75, 0, 0, 0),
    (1, 70, 0, 0, 0),
    (0, 90, 0, 0, 0),
    (1, 65, 0, 0, 0),
    (0, 100, 0, 0, 0),
    (1, 55, 0, 0, 0),

    # VOICE DISTRESS
    (0, 80, 2, 0, 1),
    (1, 85, 2, 0, 1),
    (0, 110, 2, 0, 1),
    (1, 70, 2, 0, 1),
    (0, 95, 2, 0, 1),
    (1, 115, 2, 0, 1),

    # HEART RATE
    (0, 140, 0, 0, 2),
    (1, 160, 0, 0, 2),
    (0, 45, 0, 0, 2),
    (1, 40, 0, 0, 2),
    (0, 125, 0, 0, 2),
    (1, 175, 0, 0, 2),

    # GEOFENCE
    (0, 75, 0, 1, 3),
    (1, 80, 0, 1, 3),
    (0, 90, 0, 1, 3),
    (1, 70, 0, 1, 3),
    (0, 100, 0, 1, 3),
    (1, 85, 0, 1, 3),

    # CRITICAL / COMBINED TRIGGERS
    (0, 150, 2, 0, 4),
    (1, 170, 2, 1, 4),
    (0, 140, 0, 1, 4),
    (1, 80, 2, 1, 4),
    (0, 45, 2, 0, 4),
    (1, 160, 0, 1, 4)
]

columns = [
    "profile",
    "heart_rate",
    "voice_status",
    "geofence_status",
    "expected_label"
]

df = pd.DataFrame(test_cases, columns=columns)

X_test = df[
    ["profile", "heart_rate", "voice_status", "geofence_status"]
]

y_true = df["expected_label"]
y_pred = model.predict(X_test)

accuracy = accuracy_score(y_true, y_pred)
precision = precision_score(
    y_true, y_pred, average="weighted", zero_division=0
)
recall = recall_score(
    y_true, y_pred, average="weighted", zero_division=0
)
f1 = f1_score(
    y_true, y_pred, average="weighted", zero_division=0
)

print("\n========== INDEPENDENT SCENARIO TEST ==========")
print("Total Test Cases:", len(df))
print(f"Accuracy: {accuracy * 100:.2f}%")
print(f"Weighted Precision: {precision * 100:.2f}%")
print(f"Weighted Recall: {recall * 100:.2f}%")
print(f"Weighted F1-Score: {f1 * 100:.2f}%")

print("\n========== CLASSIFICATION REPORT ==========")
print(classification_report(
    y_true,
    y_pred,
    labels=range(5),
    target_names=CLASS_NAMES,
    zero_division=0
))

df["predicted_label"] = y_pred
df["expected_class"] = df["expected_label"].map(
    dict(enumerate(CLASS_NAMES))
)
df["predicted_class"] = df["predicted_label"].map(
    dict(enumerate(CLASS_NAMES))
)
df["correct"] = y_true.to_numpy() == y_pred

output_path = os.path.join(
    BASE_DIR, "independent_test_results.csv"
)
df.to_csv(output_path, index=False)

cm = confusion_matrix(
    y_true, y_pred, labels=range(5)
)

fig, ax = plt.subplots(figsize=(10, 7))

disp = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=CLASS_NAMES
)

disp.plot(
    ax=ax,
    cmap="Blues",
    xticks_rotation=35,
    colorbar=False,
    values_format="d"
)

ax.set_title(
    "TRINETRA-AI - Independent Synthetic Scenario Tests"
)

plt.tight_layout()
plt.savefig(
    os.path.join(BASE_DIR, "independent_confusion_matrix.png"),
    dpi=300
)
plt.close(fig)

print("\nResults saved to:", output_path)
print("Confusion matrix saved.")
print("Evaluation complete!")

from sklearn.metrics import multilabel_confusion_matrix

matrices = multilabel_confusion_matrix(
    y_true, y_pred, labels=[0, 1, 2, 3, 4]
)

rows = []

for name, matrix in zip(CLASS_NAMES, matrices):
    tn, fp, fn, tp = matrix.ravel()

    rows.append([
        name, int(tp), int(tn), int(fp), int(fn)
    ])

table_df = pd.DataFrame(
    rows, columns=["Class", "TP", "TN", "FP", "FN"]
)

# Save CSV
table_df.to_csv(
    os.path.join(BASE_DIR, "TP_TN_FP_FN_Table.csv"),
    index=False
)

# Generate table image
fig, ax = plt.subplots(figsize=(11, 3.5))
ax.axis("off")

table = ax.table(
    cellText=table_df.values,
    colLabels=table_df.columns,
    loc="center",
    cellLoc="center"
)

table.auto_set_font_size(False)
table.set_fontsize(12)
table.scale(1, 1.8)

plt.tight_layout()
plt.savefig(
    os.path.join(BASE_DIR, "TP_TN_FP_FN_Table.png"),
    dpi=300,
    bbox_inches="tight"
)
plt.close()

print("\n========== AUTOMATIC TP TN FP FN TABLE ==========")
print(table_df.to_string(index=False))
print("\nTable image and CSV saved successfully!")
import tensorflow as tf
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.metrics import confusion_matrix
from sklearn.metrics import classification_report
from collections import Counter

print("Loading Saved Model...")

model = tf.keras.models.load_model(
    "multi_cancer_classifier.h5"
)

print("Model Loaded Successfully")

# Dataset Path

dataset_path = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer\Multi Cancer\Multi Cancer"

print("Loading Validation Dataset...")

val_ds = tf.keras.utils.image_dataset_from_directory(
    dataset_path,
    validation_split=0.2,
    subset="validation",
    seed=42,
    image_size=(64, 64),   # IMPORTANT: Must match training image size
    batch_size=32,
    shuffle=False
)

print("Validation Dataset Loaded")

# Class Names

class_names = val_ds.class_names

print("\nClasses Found:")
print(class_names)

# Store labels

y_true = []
y_pred = []

print("\nGenerating Predictions...")

for images, labels in val_ds:

    predictions = model.predict(
        images,
        verbose=0
    )

    predicted_labels = np.argmax(
        predictions,
        axis=1
    )

    y_true.extend(labels.numpy())
    y_pred.extend(predicted_labels)

print("Predictions Completed")

# Convert to numpy arrays

y_true = np.array(y_true)
y_pred = np.array(y_pred)

# Debug Information

print("\nUnique True Labels:")
print(sorted(set(y_true)))

print("\nUnique Predicted Labels:")
print(sorted(set(y_pred)))

print("\nTrue Label Counts:")
print(Counter(y_true))

print("\nPredicted Label Counts:")
print(Counter(y_pred))

# -----------------------------
# CONFUSION MATRIX
# -----------------------------

print("\nCreating Confusion Matrix...")

cm = confusion_matrix(
    y_true,
    y_pred,
    labels=list(range(len(class_names)))
)

plt.figure(figsize=(12, 10))

sns.heatmap(
    cm,
    annot=True,
    fmt='d',
    cmap='Blues',
    xticklabels=class_names,
    yticklabels=class_names
)

plt.title(
    "Multi Cancer Confusion Matrix"
)

plt.xlabel(
    "Predicted Class"
)

plt.ylabel(
    "Actual Class"
)

plt.tight_layout()

plt.savefig(
    "confusion_matrix.png",
    dpi=300
)

plt.show()

print("Confusion Matrix Saved")

# -----------------------------
# CLASSIFICATION REPORT
# -----------------------------

print("\nClassification Report:\n")

report = classification_report(
    y_true,
    y_pred,
    labels=list(range(len(class_names))),
    target_names=class_names,
    zero_division=0
)

print(report)

with open(
    "classification_report.txt",
    "w"
) as f:

    f.write(report)

print("\nClassification Report Saved")

# -----------------------------
# OVERALL ACCURACY
# -----------------------------

accuracy = np.mean(
    y_true == y_pred
)

print(
    f"\nOverall Validation Accuracy: {accuracy:.4f}"
)
import os
import numpy as np

from tensorflow.keras.models import load_model
from sklearn.metrics import (
    classification_report,
    confusion_matrix
)

from generators import validation_generator

os.makedirs("outputs", exist_ok=True)

MODEL_PATH = "saved_model/cancer_model.keras"

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(
        f"\nModel not found:\n{MODEL_PATH}\n\nRun 04_train_model.py first."
    )

model = load_model(MODEL_PATH)

print("Model Loaded Successfully")

predictions = model.predict(
    validation_generator,
    verbose=1
)

predicted_classes = np.argmax(
    predictions,
    axis=1
)

true_classes = validation_generator.classes

class_names = list(
    validation_generator.class_indices.keys()
)

report = classification_report(
    true_classes,
    predicted_classes,
    target_names=class_names
)

print("\nClassification Report:\n")
print(report)

with open(
    "outputs/classification_report.txt",
    "w"
) as f:
    f.write(report)

cm = confusion_matrix(
    true_classes,
    predicted_classes
)

np.save(
    "outputs/confusion_matrix.npy",
    cm
)

np.save(
    "outputs/predictions.npy",
    predictions
)

np.save(
    "outputs/true_classes.npy",
    true_classes
)

print("\nPredictions Saved Successfully")
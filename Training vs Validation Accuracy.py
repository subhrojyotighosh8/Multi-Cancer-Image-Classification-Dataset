import pickle
import matplotlib.pyplot as plt
import os

os.makedirs("outputs", exist_ok=True)

with open("history/history.pkl", "rb") as f:
    history = pickle.load(f)

# ==================================================
# Training Accuracy vs Validation Accuracy
# ==================================================

plt.figure(figsize=(8,5))

plt.plot(
    history["accuracy"],
    marker="o",
    label="Training Accuracy"
)

plt.plot(
    history["val_accuracy"],
    marker="s",
    label="Validation Accuracy"
)

plt.title("Training vs Validation Accuracy")

plt.xlabel("Epoch")

plt.ylabel("Accuracy")

plt.legend()

plt.grid(True)

plt.savefig(
    "outputs/training_validation_accuracy.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
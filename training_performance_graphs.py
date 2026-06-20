import pickle
import matplotlib.pyplot as plt

with open(
    "history/history.pkl",
    "rb"
) as f:

    history = pickle.load(f)

# Accuracy

plt.figure(figsize=(8,5))

plt.plot(
    history["accuracy"],
    label="Training Accuracy"
)

plt.plot(
    history["val_accuracy"],
    label="Validation Accuracy"
)

plt.legend()

plt.title("Accuracy vs Epoch")

plt.savefig(
    "outputs/accuracy_curve.png"
)

plt.show()

# Loss

plt.figure(figsize=(8,5))

plt.plot(
    history["loss"],
    label="Training Loss"
)

plt.plot(
    history["val_loss"],
    label="Validation Loss"
)

plt.legend()

plt.title("Loss vs Epoch")

plt.savefig(
    "outputs/loss_curve.png"
)

plt.show()
import pickle
import matplotlib.pyplot as plt
import os

# Create outputs folder if it doesn't exist
os.makedirs("outputs", exist_ok=True)

# Load training history
with open("history/history.pkl", "rb") as f:
    history = pickle.load(f)

# Plot Training vs Validation Loss
plt.figure(figsize=(8, 5))

plt.plot(
    history["loss"],
    marker="o",
    label="Training Loss"
)

plt.plot(
    history["val_loss"],
    marker="s",
    label="Validation Loss"
)

plt.title("Training Loss vs Validation Loss")

plt.xlabel("Epoch")
plt.ylabel("Loss")

plt.legend()
plt.grid(True)

plt.savefig(
    "outputs/training_validation_loss.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Graph saved as outputs/training_validation_loss.png")
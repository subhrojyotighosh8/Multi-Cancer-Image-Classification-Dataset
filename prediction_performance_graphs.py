import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

cm = np.load(
    "outputs/confusion_matrix.npy"
)

cm_normalized = (
    cm.astype("float")
    /
    cm.sum(axis=1)[:, np.newaxis]
)

plt.figure(figsize=(10,8))

sns.heatmap(
    cm_normalized,
    annot=True,
    cmap="Blues"
)

plt.title(
    "Normalized Confusion Matrix"
)

plt.savefig(
    "outputs/confusion_matrix.png"
)

plt.show()

# Per-Class Accuracy

class_accuracy = (
    cm.diagonal()
    /
    cm.sum(axis=1)
)

plt.figure(figsize=(10,5))

plt.bar(
    range(len(class_accuracy)),
    class_accuracy
)

plt.title(
    "Per-Class Accuracy"
)

plt.savefig(
    "outputs/per_class_accuracy.png"
)

plt.show()

# Correct vs Incorrect

correct = np.sum(
    cm.diagonal()
)

incorrect = np.sum(cm) - correct

plt.figure(figsize=(6,6))

plt.pie(
    [correct, incorrect],
    labels=["Correct", "Incorrect"],
    autopct="%1.1f%%"
)

plt.savefig(
    "outputs/correct_vs_incorrect.png"
)

plt.show()
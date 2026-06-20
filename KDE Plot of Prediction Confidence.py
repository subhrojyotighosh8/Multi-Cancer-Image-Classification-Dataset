import os
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

# =====================================================
# CREATE OUTPUT DIRECTORY
# =====================================================

os.makedirs("outputs", exist_ok=True)

# =====================================================
# LOAD PREDICTIONS
# =====================================================

predictions_file = "outputs/predictions.npy"

if not os.path.exists(predictions_file):
    raise FileNotFoundError(
        "predictions.npy not found.\n"
        "Run 05_make_predictions.py first."
    )

predictions = np.load(predictions_file)

# =====================================================
# EXTRACT CONFIDENCE SCORES
# =====================================================

confidence_scores = np.max(
    predictions,
    axis=1
)

print(f"Total Predictions: {len(confidence_scores)}")
print(f"Mean Confidence: {confidence_scores.mean():.4f}")
print(f"Maximum Confidence: {confidence_scores.max():.4f}")
print(f"Minimum Confidence: {confidence_scores.min():.4f}")

# =====================================================
# KDE PLOT
# =====================================================

plt.figure(figsize=(10, 6))

sns.kdeplot(
    confidence_scores,
    fill=True
)

plt.title(
    "Kernel Density Estimate of Prediction Confidence",
    fontsize=14
)

plt.xlabel(
    "Prediction Confidence",
    fontsize=12
)

plt.ylabel(
    "Density",
    fontsize=12
)

plt.grid(True)

plt.tight_layout()

# =====================================================
# SAVE GRAPH
# =====================================================

output_file = "outputs/kde_confidence.png"

plt.savefig(
    output_file,
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print(f"\nGraph saved successfully:")
print(output_file)
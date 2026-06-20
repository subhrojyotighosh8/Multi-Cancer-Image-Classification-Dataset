# ==========================================================
# CORRELATION HEATMAP OF PERFORMANCE METRICS
# ==========================================================

import os
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# ==========================================================
# CREATE OUTPUT DIRECTORY
# ==========================================================

os.makedirs("outputs", exist_ok=True)

# ==========================================================
# LOAD PREDICTIONS
# ==========================================================

predictions_file = "outputs/predictions.npy"
true_classes_file = "outputs/true_classes.npy"

if not os.path.exists(predictions_file):
    raise FileNotFoundError(
        "predictions.npy not found.\n"
        "Run 05_make_predictions.py first."
    )

if not os.path.exists(true_classes_file):
    raise FileNotFoundError(
        "true_classes.npy not found.\n"
        "Run 05_make_predictions.py first."
    )

predictions = np.load(predictions_file)
true_classes = np.load(true_classes_file)

# ==========================================================
# EXTRACT PERFORMANCE METRICS
# ==========================================================

predicted_classes = np.argmax(
    predictions,
    axis=1
)

confidence_scores = np.max(
    predictions,
    axis=1
)

correct_predictions = (
    predicted_classes == true_classes
).astype(int)

# ==========================================================
# CREATE METRICS DATAFRAME
# ==========================================================

metrics_df = pd.DataFrame({
    "True_Class": true_classes,
    "Predicted_Class": predicted_classes,
    "Confidence": confidence_scores,
    "Correct": correct_predictions
})

print("\nPerformance Metrics Preview:")
print(metrics_df.head())

# ==========================================================
# CORRELATION MATRIX
# ==========================================================

correlation_matrix = metrics_df.corr(numeric_only=True)

print("\nCorrelation Matrix:")
print(correlation_matrix)

# ==========================================================
# PLOT HEATMAP
# ==========================================================

plt.figure(figsize=(10, 8))

sns.heatmap(
    correlation_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    linewidths=0.5,
    square=True
)

plt.title(
    "Correlation Heatmap of Performance Metrics",
    fontsize=16
)

plt.tight_layout()

# ==========================================================
# SAVE FIGURE
# ==========================================================

output_file = "outputs/correlation_heatmap.png"

plt.savefig(
    output_file,
    dpi=300,
    bbox_inches="tight"
)

print(f"\nHeatmap saved successfully:")
print(output_file)

# ==========================================================
# DISPLAY FIGURE
# ==========================================================

plt.show()

print("\nDone!")
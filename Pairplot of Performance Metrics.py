# ==========================================================
# PAIRPLOT OF PERFORMANCE METRICS
# OPTIMIZED FOR LARGE DATASETS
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
# LOAD FILES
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

print("Loading prediction files...")

predictions = np.load(predictions_file)
true_classes = np.load(true_classes_file)

print("Files loaded successfully.")

# ==========================================================
# EXTRACT METRICS
# ==========================================================

predicted_classes = np.argmax(
    predictions,
    axis=1
)

confidence_scores = np.max(
    predictions,
    axis=1
)

correct_prediction = (
    predicted_classes == true_classes
).astype(int)

# ==========================================================
# CREATE DATAFRAME
# ==========================================================

metrics_df = pd.DataFrame({
    "True_Class": true_classes,
    "Predicted_Class": predicted_classes,
    "Confidence": confidence_scores,
    "Correct": correct_prediction
})

print("\nDataset Shape:")
print(metrics_df.shape)

print("\nFirst Five Rows:")
print(metrics_df.head())

# ==========================================================
# BASIC STATISTICS
# ==========================================================

print("\nConfidence Statistics")
print(metrics_df["Confidence"].describe())

print("\nAccuracy")
print(
    round(
        metrics_df["Correct"].mean() * 100,
        2
    ),
    "%"
)

# ==========================================================
# SAMPLE DATA
# ==========================================================

MAX_POINTS = 3000

if len(metrics_df) > MAX_POINTS:

    sample_df = metrics_df.sample(
        n=MAX_POINTS,
        random_state=42
    )

    print(
        f"\nUsing random sample of "
        f"{MAX_POINTS} observations "
        f"for faster plotting."
    )

else:

    sample_df = metrics_df

# ==========================================================
# CREATE PAIRPLOT
# ==========================================================

print("\nGenerating pairplot...")

sns.set_style("whitegrid")

pair_plot = sns.pairplot(
    sample_df,
    hue="Correct",
    diag_kind="hist",
    corner=True,
    plot_kws={
        "alpha": 0.5,
        "s": 25
    }
)

pair_plot.fig.suptitle(
    "Pairplot of Performance Metrics",
    fontsize=16,
    y=1.02
)

# ==========================================================
# SAVE FIGURE
# ==========================================================

output_file = "outputs/pairplot_metrics.png"

pair_plot.savefig(
    output_file,
    dpi=300,
    bbox_inches="tight"
)

print(
    f"\nPairplot saved successfully:\n"
    f"{output_file}"
)

# ==========================================================
# DISPLAY
# ==========================================================

plt.show()

print("\nDone!")
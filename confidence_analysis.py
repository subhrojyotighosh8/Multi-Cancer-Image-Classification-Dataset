import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

predictions = np.load(
    "outputs/predictions.npy"
)

confidence_scores = np.max(
    predictions,
    axis=1
)

predicted_classes = np.argmax(
    predictions,
    axis=1
)

# Histogram

plt.figure(figsize=(8,5))

sns.histplot(
    confidence_scores,
    bins=30,
    kde=True
)

plt.title(
    "Prediction Confidence Histogram"
)

plt.savefig(
    "outputs/confidence_histogram.png"
)

plt.show()

# Boxplot

plt.figure(figsize=(10,5))

sns.boxplot(
    x=predicted_classes,
    y=confidence_scores
)

plt.title(
    "Confidence by Class"
)

plt.savefig(
    "outputs/confidence_boxplot.png"
)

plt.show()

# Violin

plt.figure(figsize=(10,5))

sns.violinplot(
    x=predicted_classes,
    y=confidence_scores
)

plt.title(
    "Confidence Violin Plot"
)

plt.savefig(
    "outputs/confidence_violin.png"
)

plt.show()

# Countplot

df = pd.DataFrame({
    "Predicted Class": predicted_classes
})

plt.figure(figsize=(10,5))

sns.countplot(
    data=df,
    x="Predicted Class"
)

plt.savefig(
    "outputs/predicted_class_distribution.png"
)

plt.show()
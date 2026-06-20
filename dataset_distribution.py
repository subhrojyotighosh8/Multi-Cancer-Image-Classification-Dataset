import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

sns.set_style("whitegrid")
plt.rcParams['figure.dpi'] = 300

dataset_path = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer\Multi Cancer\Multi Cancer"

data = []

for cancer_type in os.listdir(dataset_path):

    cancer_path = os.path.join(
        dataset_path,
        cancer_type
    )

    if os.path.isdir(cancer_path):

        count = 0

        for root, dirs, files in os.walk(cancer_path):

            count += len(
                [f for f in files if f.endswith(".jpg")]
            )

        data.append(
            [cancer_type, count]
        )

df = pd.DataFrame(
    data,
    columns=[
        "Cancer Type",
        "Images"
    ]
)

plt.figure(figsize=(12,6))

sns.barplot(
    data=df,
    x="Cancer Type",
    y="Images",
    palette="viridis"
)

plt.xticks(rotation=45)
plt.title(
    "Distribution of Cancer Images",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    "dataset_distribution.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.figure(figsize=(8,8))

plt.pie(
    df["Images"],
    labels=df["Cancer Type"],
    autopct="%1.1f%%"
)

plt.title(
    "Cancer Dataset Composition",
    fontsize=16,
    fontweight="bold"
)

plt.savefig(
    "dataset_pie_chart.png",
    dpi=300
)

plt.show()
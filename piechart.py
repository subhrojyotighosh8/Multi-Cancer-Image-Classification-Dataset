import matplotlib.pyplot as plt
dataset_path = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer\Multi Cancer\Multi Cancer"

data = []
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
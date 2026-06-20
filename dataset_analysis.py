import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

dataset_path = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer\Multi Cancer\Multi Cancer"

class_counts = {}

for class_name in os.listdir(dataset_path):

    class_folder = os.path.join(
        dataset_path,
        class_name
    )

    if os.path.isdir(class_folder):

        total_images = 0

        for root, dirs, files in os.walk(class_folder):

            total_images += len(
                [f for f in files if f.endswith(".jpg")]
            )

        class_counts[class_name] = total_images

df = pd.DataFrame(
    list(class_counts.items()),
    columns=["Cancer Type","Images"]
)

print(df)

plt.figure(figsize=(10,5))

sns.barplot(
    x=df["Cancer Type"],
    y=df["Images"]
)

plt.xticks(rotation=45)

plt.show()
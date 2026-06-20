import os
import random
import matplotlib.pyplot as plt

from PIL import Image

dataset_path = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer\Multi Cancer\Multi Cancer"

fig, axes = plt.subplots(
    2,
    4,
    figsize=(15,8)
)

axes = axes.flatten()

cancer_types = os.listdir(dataset_path)

for idx, cancer_type in enumerate(cancer_types):

    cancer_folder = os.path.join(
        dataset_path,
        cancer_type
    )

    subclasses = os.listdir(cancer_folder)

    subclass = random.choice(subclasses)

    subclass_path = os.path.join(
        cancer_folder,
        subclass
    )

    image_file = random.choice(
        os.listdir(subclass_path)
    )

    image_path = os.path.join(
        subclass_path,
        image_file
    )

    img = Image.open(image_path)

    axes[idx].imshow(img)

    axes[idx].set_title(
        cancer_type,
        fontsize=10,
        fontweight='bold'
    )

    axes[idx].axis("off")

plt.suptitle(
    "Representative Images from 8 Cancer Classes",
    fontsize=16,
    fontweight="bold"
)

plt.tight_layout()

plt.savefig(
    "sample_images_grid.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
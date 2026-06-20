# ==========================================================
# CREATE GENERATORS FOR MULTI CANCER DATASET
# SAVES FLATTENED DATASET TO E DRIVE
# ==========================================================

import os
import shutil
from tensorflow.keras.preprocessing.image import ImageDataGenerator

# ==========================================================
# SOURCE DATASET (ORIGINAL)
# ==========================================================

SOURCE_DATASET = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer\Multi Cancer\Multi Cancer"

# ==========================================================
# TARGET DATASET (E DRIVE)
# ==========================================================

TARGET_DATASET = r"E:\Cancer_8_Class"

# ==========================================================
# VERIFY SOURCE DATASET
# ==========================================================

print("=" * 60)
print("VERIFYING SOURCE DATASET")
print("=" * 60)

if not os.path.exists(SOURCE_DATASET):
    raise FileNotFoundError(
        f"Dataset not found:\n{SOURCE_DATASET}"
    )

print("Dataset Found!")

# ==========================================================
# CREATE TARGET FOLDER
# ==========================================================

os.makedirs(TARGET_DATASET, exist_ok=True)

# ==========================================================
# FLATTEN DATASET
# ==========================================================

print("\nCreating flattened dataset on E drive...\n")

total_images = 0

for cancer_type in sorted(os.listdir(SOURCE_DATASET)):

    cancer_path = os.path.join(
        SOURCE_DATASET,
        cancer_type
    )

    if not os.path.isdir(cancer_path):
        continue

    target_class_folder = os.path.join(
        TARGET_DATASET,
        cancer_type
    )

    os.makedirs(
        target_class_folder,
        exist_ok=True
    )

    class_count = 0

    print(f"\nProcessing {cancer_type}")

    for subclass in os.listdir(cancer_path):

        subclass_path = os.path.join(
            cancer_path,
            subclass
        )

        if not os.path.isdir(subclass_path):
            continue

        print(f"   Subclass: {subclass}")

        for root, dirs, files in os.walk(subclass_path):

            for file in files:

                if file.lower().endswith(
                    (
                        ".jpg",
                        ".jpeg",
                        ".png",
                        ".bmp",
                        ".tif",
                        ".tiff",
                        ".webp"
                    )
                ):

                    source_file = os.path.join(
                        root,
                        file
                    )

                    unique_name = (
                        subclass
                        + "_"
                        + str(class_count)
                        + "_"
                        + file
                    )

                    destination_file = os.path.join(
                        target_class_folder,
                        unique_name
                    )

                    try:
                        shutil.copy2(
                            source_file,
                            destination_file
                        )

                        class_count += 1
                        total_images += 1

                    except Exception as e:
                        print(
                            f"Error copying {file}: {e}"
                        )

    print(
        f"Images Copied: {class_count}"
    )

# ==========================================================
# VERIFY NEW DATASET
# ==========================================================

print("\n")
print("=" * 60)
print("VERIFYING NEW DATASET")
print("=" * 60)

grand_total = 0

for cls in sorted(os.listdir(TARGET_DATASET)):

    cls_path = os.path.join(
        TARGET_DATASET,
        cls
    )

    if not os.path.isdir(cls_path):
        continue

    image_count = len(
        [
            f
            for f in os.listdir(cls_path)
            if f.lower().endswith(
                (
                    ".jpg",
                    ".jpeg",
                    ".png",
                    ".bmp",
                    ".tif",
                    ".tiff",
                    ".webp"
                )
            )
        ]
    )

    grand_total += image_count

    print(f"{cls}: {image_count} images")

print(f"\nTotal Images: {grand_total}")

# ==========================================================
# IMAGE DATA GENERATOR
# ==========================================================

datagen = ImageDataGenerator(
    rescale=1.0/255.0,
    validation_split=0.20,
    rotation_range=20,
    width_shift_range=0.10,
    height_shift_range=0.10,
    zoom_range=0.10,
    horizontal_flip=True,
    fill_mode="nearest"
)

# ==========================================================
# TRAIN GENERATOR
# ==========================================================

train_generator = datagen.flow_from_directory(
    TARGET_DATASET,
    target_size=(224,224),
    batch_size=32,
    class_mode="categorical",
    subset="training",
    shuffle=True,
    seed=42
)

# ==========================================================
# VALIDATION GENERATOR
# ==========================================================

validation_generator = datagen.flow_from_directory(
    TARGET_DATASET,
    target_size=(224,224),
    batch_size=32,
    class_mode="categorical",
    subset="validation",
    shuffle=False,
    seed=42
)

# ==========================================================
# CLASS LABELS
# ==========================================================

print("\n")
print("=" * 60)
print("CLASS LABELS")
print("=" * 60)

print(train_generator.class_indices)

class_names = list(
    train_generator.class_indices.keys()
)

print("\nNumber of Classes:", len(class_names))

print("\nClass Names:")

for idx, name in enumerate(class_names):
    print(f"{idx} --> {name}")

# ==========================================================
# GENERATOR STATS
# ==========================================================

print("\n")
print("=" * 60)
print("GENERATOR STATISTICS")
print("=" * 60)

print(
    f"Training Images: {train_generator.samples}"
)

print(
    f"Validation Images: {validation_generator.samples}"
)

print(
    f"Training Batches: {len(train_generator)}"
)

print(
    f"Validation Batches: {len(validation_generator)}"
)

# ==========================================================
# SAVE CLASS NAMES
# ==========================================================

with open(
    r"E:\Cancer_8_Class\class_names.txt",
    "w"
) as f:

    for cls in class_names:
        f.write(cls + "\n")

print("\nclass_names.txt saved")

# ==========================================================
# COMPLETE
# ==========================================================

print("\n")
print("=" * 60)
print("GENERATOR CREATION COMPLETED")
print("=" * 60)
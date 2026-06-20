import os

dataset_path = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer\Multi Cancer\Multi Cancer"

total_images = 0

for cancer_type in os.listdir(dataset_path):

    cancer_path = os.path.join(
        dataset_path,
        cancer_type
    )

    if not os.path.isdir(cancer_path):
        continue

    cancer_count = 0

    for subclass in os.listdir(cancer_path):

        subclass_path = os.path.join(
            cancer_path,
            subclass
        )

        if not os.path.isdir(subclass_path):
            continue

        images = [
            f for f in os.listdir(subclass_path)
            if f.lower().endswith(
                (".jpg",".jpeg",".png",".bmp")
            )
        ]

        cancer_count += len(images)

    total_images += cancer_count

    print(
        f"{cancer_type}: {cancer_count} images"
    )

print("\nTotal Images:", total_images)
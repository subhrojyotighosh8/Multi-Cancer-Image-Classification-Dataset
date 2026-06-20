import os

dataset_path = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer"

image_count = 0

for root, dirs, files in os.walk(dataset_path):

    for file in files:

        if file.lower().endswith(
            (".jpg", ".jpeg", ".png")
        ):
            image_count += 1

print(f"Total Images = {image_count}")
import os

dataset_path = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer\Multi Cancer\Multi Cancer"

print("Dataset Exists:", os.path.exists(dataset_path))
print("Dataset Path:", dataset_path)

if not os.path.exists(dataset_path):
    print("Dataset folder not found!")
    exit()

print("\nClasses Found:")

classes = os.listdir(dataset_path)
print(classes)

print("\nImage Count Per Class:")

for cls in classes:
    class_path = os.path.join(dataset_path, cls)

    if os.path.isdir(class_path):

        image_count = len([
            f for f in os.listdir(class_path)
            if f.lower().endswith(
                ('.jpg', '.jpeg', '.png', '.bmp')
            )
        ])

        print(f"{cls}: {image_count} images")
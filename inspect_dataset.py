import os

dataset_path = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer\Multi Cancer\Multi Cancer"

for cls in os.listdir(dataset_path):

    class_path = os.path.join(dataset_path, cls)

    if os.path.isdir(class_path):

        print(f"\n{'='*50}")
        print(cls)
        print('='*50)

        try:
            print(os.listdir(class_path)[:10])
        except:
            pass
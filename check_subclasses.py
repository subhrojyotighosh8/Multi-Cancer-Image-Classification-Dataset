import os

path = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer\Multi Cancer"

for folder in os.listdir(path):

    folder_path = os.path.join(path, folder)

    if os.path.isdir(folder_path):

        print("\n", folder)
        print(os.listdir(folder_path)[:20])
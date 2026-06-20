import os

path = r"C:\Users\subhr\Downloads\Cancer Project\Multi_Cancer\Multi Cancer\ALL"

print("Path exists:", os.path.exists(path))

if os.path.exists(path):
    print(os.listdir(path)[:20])
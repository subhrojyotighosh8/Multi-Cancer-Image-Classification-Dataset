import os

root = r"C:\Users\subhr\Downloads\Cancer Project"

for current_path, dirs, files in os.walk(root):

    print("\nFOLDER:")
    print(current_path)

    if dirs:
        print("SUBFOLDERS:")
        print(dirs[:10])

    if files:
        print("FILES:")
        print(files[:10])

    print("-" * 60)

    # Limit output
    if current_path.count("\\") > root.count("\\") + 4:
        break
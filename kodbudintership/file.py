import os

folder_path = "."
files = os.listdir(folder_path)

count = 1

for file in files:
    if file.startswith("file_") and file.endswith(".txt"):
        old_path = os.path.join(folder_path, file)

        new_name = f"example_{count}.txt"
        new_path = os.path.join(folder_path, new_name)

        os.rename(old_path, new_path)

        count += 1

print("Files renamed again.")
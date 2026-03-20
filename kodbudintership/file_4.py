import os

folderpath = "."   # current folder

files = os.listdir(folderpath)

count = 1

for file in files:
    old_path = os.path.join(folderpath, file)

    name, ext = os.path.splitext(file)

    new_name = f"file_{count}{ext}"
    new_path = os.path.join(folderpath, new_name)

    os.rename(old_path, new_path)

    count += 1

print("Files renamed successfully!")
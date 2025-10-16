import os, shutil

folder = input("Enter folder path: ")

for file in os.listdir(folder):
    name, ext = os.path.splitext(file)
    ext = ext[1:]
    if ext == '':
        continue
    dest_folder = os.path.join(folder, ext.upper())
    os.makedirs(dest_folder, exist_ok=True)
    shutil.move(os.path.join(folder, file), os.path.join(dest_folder, file))

print("✅ Files organized by type!")


import os
import shutil

# Define source and destination directories
source_folder = "source_images"
destination_folder = "destination_images"

# Create destination folder if it doesn't exist
if not os.path.exists(destination_folder):
    os.makedirs(destination_folder)

# Move all .jpg files from source to destination
moved_files = 0
for filename in os.listdir(source_folder):
    if filename.lower().endswith(".jpg"):
        source_path = os.path.join(source_folder, filename)
        destination_path = os.path.join(destination_folder, filename)
        shutil.move(source_path, destination_path)
        moved_files += 1

print(f"{moved_files} .jpg file(s) moved to '{destination_folder}' folder.")

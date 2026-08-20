import os
import shutil
import argparse

parser = argparse.ArgumentParser(description="Bulk File Organizer & Renamer")
parser.add_argument("--source", type=str, required=True, help="Path to the folder to organize")
parser.add_argument("--prefix", type=str, default="", help="Custom prefix for renamed files")
args = parser.parse_args()

source_folder = "test_folder"

folder_map = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "PDFs",
    ".txt": "TextFiles",
    ".docx": "Documents",
    ".pptx": "Documents",
    ".xlsx": "Documents",
    ".csv": "Data",
    ".py": "Code",
    ".mp3": "Audio",
    ".mp4": "Video",
}

counters = {}

files = os.listdir(source_folder)

for file in files:
    if os.path.isfile(os.path.join(source_folder,file)):
        extension = os.path.splitext(file)[1].lower()
        destination_folder = folder_map.get(extension, "Other")
        folder_path = os.path.join(source_folder, destination_folder)
        os.makedirs(folder_path, exist_ok=True)

        count = counters.get(destination_folder, 0) + 1
        counters[destination_folder] = count

        if args.prefix:
            new_name = f"{args.prefix}_{count:03d}{extension}"
        else:
            new_name = f"{destination_folder.lower()}_{count:03d}{extension}"
            
        shutil.move(os.path.join(source_folder, file), os.path.join(folder_path, new_name))
        print(f"{file} --> {destination_folder}/{new_name}")

print("\n--- Summary ---")
total = sum(counters.values())
print(f"Total files organized: {total}")
for folder, count in counters.items():
    print(f"  {folder}: {count} files")

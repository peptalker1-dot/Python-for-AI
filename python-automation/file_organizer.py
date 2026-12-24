
from pathlib import Path
import shutil

downloads = Path.home() / "Downloads"

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".webp"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mov", ".mkv"],
    "Archives": [".zip", ".rar"],
    "Python": [".py"]
}

for folder, extensions in file_types.items():

    destination = downloads / folder
    destination.mkdir(exist_ok=True)

    for file in downloads.iterdir():

        if file.is_file() and file.suffix.lower() in extensions:

            shutil.move(str(file), str(destination / file.name))

print("Files organized successfully!")

import os
import shutil
import logging

# CONFIG
SOURCE_FOLDER = "C:/Users/YourName/Downloads"  # Change this
DRY_RUN = True  # Set to False to actually move files
LOG_FILE = "file_organizer.log"

# Setup logging
logging.basicConfig(
    filename=LOG_FILE,
    level=logging.INFO,
    format="%(asctime)s - %(message)s"
)

def get_destination_folder(extension):
    """Return folder name based on file extension"""
    ext = extension.lower()

    if ext in [".jpg", ".jpeg", ".png", ".gif"]:
        return "Images"
    elif ext in [".pdf", ".docx", ".txt"]:
        return "Documents"
    elif ext in [".mp4", ".mkv", ".avi"]:
        return "Videos"
    elif ext in [".mp3", ".wav"]:
        return "Music"
    else:
        return "Others"


def resolve_name_collision(destination_path):
    """Rename file if it already exists"""
    base, ext = os.path.splitext(destination_path)
    counter = 1

    while os.path.exists(destination_path):
        destination_path = f"{base}_{counter}{ext}"
        counter += 1

    return destination_path


def organize_files():
    for filename in os.listdir("c:/Users/morris samuel/OneDrive/Desktop"):
        file_path = os.path.join( "c:/Users/morris samuel/OneDrive/Desktop", filename)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        _, extension = os.path.splitext(filename)
        folder_name = get_destination_folder(extension)

        destination_folder = os.path.join(SOURCE_FOLDER, folder_name)

        # Create folder if it doesn't exist
        if not os.path.exists(destination_folder):
            if not DRY_RUN:
                os.makedirs(destination_folder)

        destination_path = os.path.join(destination_folder, filename)
        destination_path = resolve_name_collision(destination_path)

        # Dry-run mode
        if DRY_RUN:
            print(f"[DRY RUN] Would move: {filename} → {folder_name}/")
        else:
            shutil.move(file_path, destination_path)
            logging.info(f"Moved: {filename} → {folder_name}/")
            print(f"Moved: {filename} → {folder_name}/")


if __name__ == "__main__":
    organize_files()

import os
import shutil

# File categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Audio": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"]
}


def organize_files(directory):

    if not os.path.isdir(directory):
        print("Invalid directory path!")
        return

    for filename in os.listdir(directory):

        file_path = os.path.join(directory, filename)

        if not os.path.isfile(file_path):
            continue

        extension = os.path.splitext(filename)[1].lower()

        category = "Others"

        for folder, extensions in FILE_TYPES.items():
            if extension in extensions:
                category = folder
                break

        target_folder = os.path.join(directory, category)

        os.makedirs(target_folder, exist_ok=True)

        target_path = os.path.join(target_folder, filename)

        if os.path.exists(target_path):
            print(f"Skipped duplicate: {filename}")
            continue

        shutil.move(file_path, target_path)

        print(f"Moved {filename} -> {category}")


if __name__ == "__main__":

    print("===== Smart File Organizer =====")

    folder_path = input("Enter folder path: ")

    organize_files(folder_path)

    print("File organization completed!")

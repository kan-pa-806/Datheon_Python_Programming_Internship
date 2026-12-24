
import os
import shutil

# File categories
FILE_TYPES = {
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx"],
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Archives": [".zip", ".rar", ".7z"],
    "Code": [".py", ".js", ".html", ".css", ".java"]
}

def organize_files(source_folder):

    if not os.path.exists(source_folder):
        print("Folder does not exist!")
        return

    total_moved = 0

    for filename in os.listdir(source_folder):

        file_path = os.path.join(source_folder, filename)

        if not os.path.isfile(file_path):
            continue

        extension = os.path.splitext(filename)[1].lower()

        category = "Others"

        for folder, extensions in FILE_TYPES.items():
            if extension in extensions:
                category = folder
                break

        destination_folder = os.path.join(source_folder, category)
        os.makedirs(destination_folder, exist_ok=True)

        destination_path = os.path.join(destination_folder, filename)

        if os.path.exists(destination_path):
            print(f"Skipped duplicate file: {filename}")
            continue

        shutil.move(file_path, destination_path)

        print(f"Moved: {filename} -> {category}")
        total_moved += 1

    print("\nFile Organization Completed!")
    print("Total files moved:", total_moved)


if __name__ == "__main__":
    folder_path = input("Enter folder path: ")
    organize_files(folder_path)

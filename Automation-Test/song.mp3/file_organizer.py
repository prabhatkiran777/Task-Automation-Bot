import os
import shutil


# File categories based on their extensions
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".svg"],
    "Documents": [".pdf", ".doc", ".docx", ".txt"],
    "Audio": [".mp3", ".wav", ".aac"],
    "Videos": [".mp4", ".mkv", ".avi"],
    "Spreadsheets": [".xls", ".xlsx", ".csv"]
}


def get_category(file_name):
    """
    Finds the correct category for a file
    based on its extension.
    """

    file_extension = os.path.splitext(file_name)[1].lower()

    for category, extensions in FILE_CATEGORIES.items():
        if file_extension in extensions:
            return category

    return "Others"


def organize_files(folder_path):
    """
    Moves files into folders according to their file type.
    """

    total_files_moved = 0

    for file_name in os.listdir(folder_path):

        file_path = os.path.join(folder_path, file_name)

        # Skip folders
        if os.path.isdir(file_path):
            continue

        category = get_category(file_name)

        category_folder = os.path.join(folder_path, category)

        # Create the category folder if it does not exist
        if not os.path.exists(category_folder):
            os.makedirs(category_folder)

        destination = os.path.join(category_folder, file_name)

        shutil.move(file_path, destination)

        print(f"Moved: {file_name} → {category}")

        total_files_moved += 1

    print("\nFile organization completed!")
    print(f"Total files moved: {total_files_moved}")


print("=" * 35)
print("       TASK AUTOMATION BOT")
print("=" * 35)

folder_path = input(
    "\nEnter the path of the folder you want to organize: "
)

if os.path.exists(folder_path):

    organize_files(folder_path)

else:

    print("The folder path does not exist.")
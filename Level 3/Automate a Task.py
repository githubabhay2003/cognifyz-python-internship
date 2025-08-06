import os
import shutil

def organize_folder(folder_path):
    """
    Organizes files in a given folder into subdirectories based on file extension.
    """
    try:
        # 2. Scan the folder for all files.
        files = [f for f in os.listdir(folder_path) if os.path.isfile(os.path.join(folder_path, f))]

        if not files:
            print("The folder is already empty or contains no files to organize.")
            return

        # 3. Categorize and move files.
        for file in files:
            # Get the file extension (e.g., '.txt', '.jpg').
            file_extension = os.path.splitext(file)[1].lower()
            
            if not file_extension: # Skip files with no extension
                continue

            # Define destination folder based on extension.
            # You can customize these categories.
            if file_extension in ['.jpg', '.jpeg', '.png', '.gif', '.bmp']:
                destination_folder = "Images"
            elif file_extension in ['.pdf', '.docx', '.txt', '.pptx']:
                destination_folder = "Documents"
            elif file_extension in ['.mp4', '.mov', '.avi', '.mkv']:
                destination_folder = "Videos"
            elif file_extension in ['.mp3', '.wav', '.aac']:
                destination_folder = "Audio"
            else:
                destination_folder = "Other"

            # 4. Create the destination folder if it doesn't exist.
            full_destination_path = os.path.join(folder_path, destination_folder)
            os.makedirs(full_destination_path, exist_ok=True)
            
            # 5. Move the file.
            source_path = os.path.join(folder_path, file)
            destination_path = os.path.join(full_destination_path, file)
            shutil.move(source_path, destination_path)
        
        print(f"Successfully organized all files in '{folder_path}'.")

    except FileNotFoundError:
        print(f"Error: The folder '{folder_path}' does not exist.")
    except Exception as e:
        print(f"An error occurred: {e}")


# --- Interactive Example ---
# 1. Create a sample messy folder and some dummy files for demonstration.
sample_folder_name = "messy_folder"
os.makedirs(sample_folder_name, exist_ok=True)

# Create some dummy files
dummy_files = [
    "report.docx", "family_photo.jpg", "vacation.mp4", 
    "notes.txt", "song.mp3", "archive.zip", "logo.png"
]
for f_name in dummy_files:
    with open(os.path.join(sample_folder_name, f_name), 'w') as f:
        pass # Create an empty file

print(f"Created a sample folder '{sample_folder_name}' with dummy files.\n")
input("Press Enter to run the organizer script on this folder...")

# Run the organizer on our sample folder.
organize_folder(sample_folder_name)
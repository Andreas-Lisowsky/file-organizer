import os
import shutil

def organize_folder(target_dir):
    # Map extensions to their respective folder
    extension_map = {
        '.pdf': 'Documents',
        '.docx': 'Documents',
        '.txt': 'Documents',
        '.jpg': 'Images',
        '.png': 'Images',
        '.csv': 'Data',
        '.xlsx': 'Data',
        '.exe': 'Applications',
        '.zip': 'Archives'
    }

    # Verify that the target directory exists
    if not os.path.exists(target_dir):
        print(f"Error: The directory {target_dir} does not exist")
        return
    
    # Scan all files in the target directory
    for filename in os.listdir(target_dir):
        file_path = os.path.join(target_dir, filename)

        # Skip directories, only process files
        if os.path.isdir(file_path):
            continue

        # Get file extension in lowercase
        _, extension = os.path.splitext(filename)
        extension = extension.lower()

        # Determine destination folder based on extension
        if extension in extension_map:
            folder_name = extension_map[extension]
            destination_dir = os.path.join(target_dir, folder_name)

            # Create destination folder, if it doesn't exist
            if not os.path.exists(destination_dir):
                os.makedirs(destination_dir)

            # Move file safely using try/except block
            try:
                shutil.move(file_path, destination_dir)
                print(f"Moved: {filename} -> {folder_name}/")
            except Exception as e:
                print(f"Failed to move {filename}. Error: {e}")

if __name__ == "__main__":
    # Test path: Replace with your actual test folder path on Windows 10
    # Example: r"C:\Users\YourUsername\Desktop\TestFolder"
    TARGET_PATH = r""

    print("Starting file organization...")
    organize_folder(TARGET_PATH)
    print("Process complete!")




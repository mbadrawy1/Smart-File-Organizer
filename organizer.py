import os
import shutil
from pathlib import Path

class FileOrganizer:
    def __init__(self, folder_path):
        # Convert the string path to a Path object for easier handling
        self.folder_path = Path(folder_path)

        # 1. Check if the folder exists
        if not self.folder_path.exists():
            # If it doesn't exist, create it
            self.folder_path.mkdir(parents=True, exist_ok=True)

        # 2. Define the structure
        self.structure = {
            "Images": ["jpg", "jpeg", "png", "gif", "bmp", "svg", "webp", "tiff"],
            "Documents": ["pdf", "doc", "docx", "txt", "rtf", "md", "xls", "xlsx", "ppt", "pptx"],
            "Videos": ["mp4", "mkv", "mov", "avi", "wmv", "flv", "webm"],
            "Music": ["mp3", "wav", "aac", "flac", "ogg", "m4a"],
            "Archives": ["zip", "rar", "7z", "tar", "gz", "iso"],
            "Code": ["py", "js", "html", "css", "java", "cpp", "c", "php", "rb", "json", "xml"],
            "Executables": ["exe", "dmg", "app", "deb", "rpm"]
        }

        # Create the main folder
        self.main_folder = self.folder_path / "Organized Files"
        self.main_folder.mkdir(parents=True, exist_ok=True)

    def get_file_type(self, file_extension):
        # Take the extension without the dot and convert to lowercase
        ext = file_extension.lower().lstrip('.')
        
        for category, extensions in self.structure.items():
            if ext in extensions:
                return category
        return "Others"

    def organize_files(self):
        # 1. List all items in the target folder
        items = list(self.folder_path.iterdir())
        
        # Filter out the main folder itself if it exists in the directory list
        # (though iterdir() usually lists contents, good to be safe)
        files_to_organize = [i for i in items if i.is_file()]

        organized_count = 0
        skipped_count = 0

        for file_path in files_to_organize:
            file_extension = file_path.suffix
            file_name = file_path.name
            
            # Determine the category
            file_category = self.get_file_type(file_extension)
            
            # Create the category folder inside "Organized Files"
            target_category_folder = self.main_folder / file_category
            target_category_folder.mkdir(parents=True, exist_ok=True)

            # Define the final destination path
            final_destination = target_category_folder / file_name

            try:
                # Check if file already exists in destination to avoid overwrite
                # (simple but effective for this version)
                if final_destination.exists():
                    print(f"Skipping {file_name}: Already exists in destination.")
                    skipped_count += 1
                    continue

                # Move the file
                shutil.move(str(file_path), str(final_destination))
                print(f"Moved {file_name} -> {file_category}/")
                organized_count += 1
                
            except Exception as e:
                print(f"Error moving {file_name}: {e}")
                skipped_count += 1

        return organized_count, skipped_count, len(files_to_organize) - organized_count - skipped_count
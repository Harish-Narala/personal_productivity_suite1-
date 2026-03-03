import os
import shutil

class FileOrganizer:

    def organize_files(self, folder_path):
        for file in os.listdir(folder_path):
            if file.endswith(".txt"):
                os.makedirs(folder_path + "/TextFiles", exist_ok=True)
                shutil.move(folder_path + "/" + file,
                            folder_path + "/TextFiles/" + file)
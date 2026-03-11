# Intern Name: Chinni Yugandhar
# Task: Automate File Management (Move text files to separate folder


import os
import shutil

# Source folder path
source_path = "C:/Users/Yugandhar/Downloads"

# Destination folder
text_folder = os.path.join(source_path, "TextFiles")

# Create folder if it does not exist
if not os.path.exists(text_folder):
    os.makedirs(text_folder)

# Scan and move text files
for file in os.listdir(source_path):
    file_path = os.path.join(source_path, file)

    if os.path.isfile(file_path) and file.endswith(".txt"):
        shutil.move(file_path, os.path.join(text_folder, file))

print("Text file automation completed successfully")


import os
import shutil
import tkinter as tk
from tkinter import filedialog

def organize_files(source_dir):
    for filename in os.listdir(source_dir):
        file_path = os.path.join(source_dir, filename)
        if os.path.isfile(file_path):
            # Get the file extension
            file_extension = os.path.splitext(filename)[1][1:].lower()
            
            # Split the filename into keywords
            keywords = filename.lower().split()
            
            # Create and move based on file extension
            target_dir = os.path.join(source_dir, file_extension)
            if not os.path.exists(target_dir):
                os.makedirs(target_dir)
            shutil.move(file_path, os.path.join(target_dir, filename))
            
            # Also create and move based on keywords
            for keyword in keywords:
                keyword_dir = os.path.join(source_dir, keyword)
                if not os.path.exists(keyword_dir):
                    os.makedirs(keyword_dir)
                shutil.copy(os.path.join(target_dir, filename), os.path.join(keyword_dir, filename))

def browse_folder():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        organize_files(folder_selected)

# Create the main window
root = tk.Tk()
root.title("File Organizer")

# Create a button to browse and select the folder
browse_button = tk.Button(root, text="Browse Folder", command=browse_folder)
browse_button.pack(pady=20)

# Run the application
root.mainloop()

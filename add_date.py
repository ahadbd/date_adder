import os
from datetime import datetime
import argparse

def add_date_to_filenames(directory):
    # Get today's date in YYYY-MM-DD format
    today = datetime.now().strftime("%Y-%m-%d")
    
    # Check if directory exists
    if not os.path.exists(directory):
        print(f"Error: Directory '{directory}' does not exist.")
        return

    # Iterate over files in the directory
    for filename in os.listdir(directory):
        # Skip if it's a directory
        if os.path.isdir(os.path.join(directory, filename)):
            continue
            
        # Avoid prepending if the date is already there (simple check)
        if filename.startswith(today):
            print(f"Skipping '{filename}': Date already present.")
            continue

        # Construct new filename
        new_filename = f"{today}_{filename}"
        
        # Rename the file
        old_path = os.path.join(directory, filename)
        new_path = os.path.join(directory, new_filename)
        
        try:
            os.rename(old_path, new_path)
            print(f"Renamed: '{filename}' -> '{new_filename}'")
        except Exception as e:
            print(f"Error renaming '{filename}': {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Add today's date to the beginning of filenames in a folder.")
    parser.add_argument("directory", help="Path to the folder containing files to rename")
    
    args = parser.parse_args()
    add_date_to_filenames(args.directory)

"""
Simple demonstration script for the file_manager module.
Calls all functions and displays results for manual verification.
"""

import sys
from pathlib import Path
from file_manager import (
    list_files_in_folder,
    get_file_name,
    get_file_size,
    rename_file,
    create_folder,
    rename_folder,
    move_file
)


def main(test_folder_name: str = "test_folder"):
    """
    Demonstrate all file manager functions.
    
    Args:
        test_folder_name (str): Name of the test folder to use
    """
    print("=" * 60)
    print(f"File Manager Demonstration (Test Folder: {test_folder_name})")
    print("=" * 60)
    
    test_folder = Path(test_folder_name)
    
    # Clean up any existing test folder first
    if test_folder.exists():
        import shutil
        shutil.rmtree(test_folder)
        print(f"\nCleaned up existing test folder: {test_folder_name}")
    
    print("\n" + "-" * 60)
    print("1. Creating a test folder")
    print("-" * 60)
    try:
        created_path = create_folder(test_folder_name)
        print(f"Result: Created folder at '{created_path}'")
    except Exception as e:
        print(f"Error: {e}")
        return
    
    # Create some test files
    print("\n" + "-" * 60)
    print("Creating test files...")
    print("-" * 60)
    test_file1 = test_folder / "test_file1.txt"
    test_file2 = test_folder / "test_file2.txt"
    test_file3 = test_folder / "document.txt"
    
    test_file1.write_text("This is test file 1 content")
    test_file2.write_text("This is test file 2 with more content here")
    test_file3.write_text("Document content")
    
    print(f"Created: {test_file1.name}")
    print(f"Created: {test_file2.name}")
    print(f"Created: {test_file3.name}")
    
    print("\n" + "-" * 60)
    print("2. Listing all files in the folder")
    print("-" * 60)
    try:
        files = list_files_in_folder(test_folder_name)
        print(f"Result: Found {len(files)} file(s)")
        for file in files:
            print(f"  - {file}")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "-" * 60)
    print("3. Getting file name")
    print("-" * 60)
    try:
        file_path = str(test_file1)
        file_name = get_file_name(file_path)
        print(f"Input path: {file_path}")
        print(f"Result: File name is '{file_name}'")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "-" * 60)
    print("4. Getting file size")
    print("-" * 60)
    try:
        file_path = str(test_file1)
        file_size = get_file_size(file_path)
        print(f"Input file: {file_path}")
        print(f"Result: File size is {file_size} bytes")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "-" * 60)
    print("5. Renaming a file")
    print("-" * 60)
    try:
        old_path = str(test_file1)
        new_name = "renamed_file1.txt"
        new_path = rename_file(old_path, new_name)
        print(f"Input: Old path = '{old_path}', New name = '{new_name}'")
        print(f"Result: File renamed to '{new_path}'")
        # Update test_file1 for later use
        test_file1 = Path(new_path)
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "-" * 60)
    print("6. Creating a subfolder")
    print("-" * 60)
    try:
        subfolder_path = str(test_folder / "subfolder")
        created_subfolder = create_folder(subfolder_path)
        print(f"Result: Created subfolder at '{created_subfolder}'")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "-" * 60)
    print("7. Renaming a folder")
    print("-" * 60)
    try:
        old_folder_path = str(test_folder / "subfolder")
        new_folder_name = "renamed_subfolder"
        new_folder_path = rename_folder(old_folder_path, new_folder_name)
        print(f"Input: Old path = '{old_folder_path}', New name = '{new_folder_name}'")
        print(f"Result: Folder renamed to '{new_folder_path}'")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "-" * 60)
    print("8. Moving a file (to directory)")
    print("-" * 60)
    try:
        source_path = str(test_file2)
        destination_dir = str(test_folder / "renamed_subfolder")
        moved_path = move_file(source_path, destination_dir)
        print(f"Input: Source = '{source_path}', Destination = '{destination_dir}'")
        print(f"Result: File moved to '{moved_path}'")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "-" * 60)
    print("9. Moving a file (to specific path)")
    print("-" * 60)
    try:
        # Create a new file to move
        new_file = test_folder / "file_to_move.txt"
        new_file.write_text("Content to move")
        
        destination_path = str(test_folder / "renamed_subfolder" / "moved_file.txt")
        moved_path = move_file(str(new_file), destination_path)
        print(f"Input: Source = '{new_file}', Destination = '{destination_path}'")
        print(f"Result: File moved to '{moved_path}'")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "-" * 60)
    print("Final state - Listing all files in test folder")
    print("-" * 60)
    try:
        files = list_files_in_folder(test_folder_name)
        print(f"Result: Found {len(files)} file(s) in '{test_folder_name}':")
        for file in files:
            print(f"  - {file}")
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "=" * 60)
    print("Demonstration complete!")
    print(f"You can manually inspect the '{test_folder_name}' folder to verify the results.")
    print("=" * 60)


if __name__ == "__main__":
    # Get test folder name from command line argument or use default
    test_folder_name = sys.argv[1] if len(sys.argv) > 1 else "test_folder"
    
    print(f"\nUsing test folder: {test_folder_name}")
    print("(You can specify a different folder name as a command line argument)\n")
    
    main(test_folder_name)


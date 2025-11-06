"""
Python-based File Manager
A module providing functions for basic file and folder management operations.
"""

import os
import shutil
from pathlib import Path
from typing import List, Dict, Optional


def list_files_in_folder(folder_path: str) -> List[str]:
    """
    List all files in a folder.
    
    Args:
        folder_path (str): Path to the folder to list files from
        
    Returns:
        List[str]: List of file names (not full paths) in the folder
        
    Raises:
        FileNotFoundError: If the folder path does not exist
        NotADirectoryError: If the path exists but is not a directory
    """
    folder = Path(folder_path)
    
    if not folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {folder_path}")
    
    if not folder.is_dir():
        raise NotADirectoryError(f"Path is not a directory: {folder_path}")
    
    files = [item.name for item in folder.iterdir() if item.is_file()]
    return sorted(files)


def get_file_name(file_path: str) -> str:
    """
    Get the file name (without directory path) from a file path.
    
    Args:
        file_path (str): Full path to the file
        
    Returns:
        str: The file name (e.g., "document.txt" from "/path/to/document.txt")
        
    Raises:
        FileNotFoundError: If the file path does not exist
    """
    file = Path(file_path)
    
    if not file.exists():
        raise FileNotFoundError(f"File does not exist: {file_path}")
    
    return file.name


def get_file_size(file_path: str) -> int:
    """
    Get the size of a file in bytes.
    
    Args:
        file_path (str): Full path to the file
        
    Returns:
        int: File size in bytes
        
    Raises:
        FileNotFoundError: If the file path does not exist
        IsADirectoryError: If the path exists but is a directory
    """
    file = Path(file_path)
    
    if not file.exists():
        raise FileNotFoundError(f"File does not exist: {file_path}")
    
    if file.is_dir():
        raise IsADirectoryError(f"Path is a directory, not a file: {file_path}")
    
    return file.stat().st_size


def rename_file(old_path: str, new_name: str) -> str:
    """
    Rename a file (keeping it in the same directory).
    
    Args:
        old_path (str): Current full path to the file
        new_name (str): New name for the file (without directory path)
        
    Returns:
        str: The new full path of the renamed file
        
    Raises:
        FileNotFoundError: If the old file path does not exist
        FileExistsError: If a file with the new name already exists
        IsADirectoryError: If the old path is a directory
    """
    old_file = Path(old_path)
    
    if not old_file.exists():
        raise FileNotFoundError(f"File does not exist: {old_path}")
    
    if old_file.is_dir():
        raise IsADirectoryError(f"Cannot rename directory as file: {old_path}")
    
    new_path = old_file.parent / new_name
    
    if new_path.exists():
        raise FileExistsError(f"File already exists: {new_path}")
    
    old_file.rename(new_path)
    return str(new_path)


def create_folder(folder_path: str) -> str:
    """
    Create a new folder.
    
    Args:
        folder_path (str): Path to the folder to create
        
    Returns:
        str: The path of the created folder
        
    Raises:
        FileExistsError: If the folder already exists
    """
    folder = Path(folder_path)
    
    if folder.exists():
        raise FileExistsError(f"Folder already exists: {folder_path}")
    
    folder.mkdir(parents=True, exist_ok=False)
    return str(folder)


def rename_folder(old_path: str, new_name: str) -> str:
    """
    Rename a folder (keeping it in the same parent directory).
    
    Args:
        old_path (str): Current full path to the folder
        new_name (str): New name for the folder (without directory path)
        
    Returns:
        str: The new full path of the renamed folder
        
    Raises:
        FileNotFoundError: If the old folder path does not exist
        FileExistsError: If a folder with the new name already exists
        NotADirectoryError: If the old path is not a directory
    """
    old_folder = Path(old_path)
    
    if not old_folder.exists():
        raise FileNotFoundError(f"Folder does not exist: {old_path}")
    
    if not old_folder.is_dir():
        raise NotADirectoryError(f"Path is not a directory: {old_path}")
    
    new_path = old_folder.parent / new_name
    
    if new_path.exists():
        raise FileExistsError(f"Folder already exists: {new_path}")
    
    old_folder.rename(new_path)
    return str(new_path)


def move_file(source_path: str, destination_path: str) -> str:
    """
    Move a file from one path to another path.
    
    Args:
        source_path (str): Current full path to the file
        destination_path (str): Destination path where the file should be moved
                                (can be a file path or directory path)
        
    Returns:
        str: The final path of the moved file
        
    Raises:
        FileNotFoundError: If the source file does not exist
        FileExistsError: If a file already exists at the destination
        IsADirectoryError: If the source path is a directory
    """
    source = Path(source_path)
    
    if not source.exists():
        raise FileNotFoundError(f"Source file does not exist: {source_path}")
    
    if source.is_dir():
        raise IsADirectoryError(f"Cannot move directory as file: {source_path}")
    
    destination = Path(destination_path)
    
    # If destination is a directory, use the original filename
    if destination.is_dir():
        destination = destination / source.name
    elif destination.parent.exists() and not destination.parent.is_dir():
        raise NotADirectoryError(f"Destination parent is not a directory: {destination.parent}")
    
    # Create parent directories if they don't exist
    destination.parent.mkdir(parents=True, exist_ok=True)
    
    if destination.exists():
        raise FileExistsError(f"Destination already exists: {destination}")
    
    shutil.move(str(source), str(destination))
    return str(destination)


# Example usage
if __name__ == "__main__":
    # Example demonstrations (commented out to avoid errors if files don't exist)
    """
    # List files in a folder
    files = list_files_in_folder("./test_folder")
    print(f"Files in folder: {files}")
    
    # Get file name
    file_name = get_file_name("./test_folder/document.txt")
    print(f"File name: {file_name}")
    
    # Get file size
    size = get_file_size("./test_folder/document.txt")
    print(f"File size: {size} bytes")
    
    # Rename a file
    new_path = rename_file("./test_folder/document.txt", "renamed_document.txt")
    print(f"Renamed to: {new_path}")
    
    # Create a folder
    folder_path = create_folder("./test_folder/new_folder")
    print(f"Created folder: {folder_path}")
    
    # Rename a folder
    new_folder_path = rename_folder("./test_folder/new_folder", "renamed_folder")
    print(f"Renamed folder to: {new_folder_path}")
    
    # Move a file
    moved_path = move_file("./test_folder/file.txt", "./test_folder/renamed_folder/file.txt")
    print(f"Moved file to: {moved_path}")
    """
    print("File Manager module loaded successfully!")
    print("Available functions:")
    print("  - list_files_in_folder(folder_path)")
    print("  - get_file_name(file_path)")
    print("  - get_file_size(file_path)")
    print("  - rename_file(old_path, new_name)")
    print("  - create_folder(folder_path)")
    print("  - rename_folder(old_path, new_name)")
    print("  - move_file(source_path, destination_path)")


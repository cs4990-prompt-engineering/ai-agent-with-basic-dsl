"""
Terminal-based file organizer using OpenAI API and DSL.
Prompts user for a folder, analyzes files, gets organization suggestions from OpenAI,
and executes DSL code to organize files.

Requirements:
- OpenAI API key set as environment variable: OPENAI_API_KEY
- Install dependencies: pip install -r requirements.txt

Usage:
    python file_organizer.py
"""

import os
import sys
from pathlib import Path
from typing import Dict, List
from file_manager import list_files_in_folder, get_file_name, get_file_size
from dsl_executor import DSLExecutor
from openai import OpenAI


def get_file_extension(filename: str) -> str:
    """Extract file extension from filename."""
    return Path(filename).suffix.lower() if '.' in filename else ''


def get_file_type(extension: str) -> str:
    """Categorize file type based on extension."""
    type_map = {
        '.pdf': 'Document',
        '.doc': 'Document', '.docx': 'Document',
        '.txt': 'Document', '.rtf': 'Document',
        '.jpg': 'Image', '.jpeg': 'Image', '.png': 'Image', '.gif': 'Image',
        '.bmp': 'Image', '.svg': 'Image', '.webp': 'Image',
        '.mp4': 'Video', '.avi': 'Video', '.mov': 'Video', '.mkv': 'Video',
        '.mp3': 'Audio', '.wav': 'Audio', '.flac': 'Audio', '.m4a': 'Audio',
        '.zip': 'Archive', '.rar': 'Archive', '.7z': 'Archive', '.tar': 'Archive',
        '.xls': 'Spreadsheet', '.xlsx': 'Spreadsheet', '.csv': 'Spreadsheet',
        '.ppt': 'Presentation', '.pptx': 'Presentation',
        '.py': 'Code', '.js': 'Code', '.java': 'Code', '.cpp': 'Code',
        '.html': 'Code', '.css': 'Code', '.json': 'Code',
    }
    return type_map.get(extension, 'Other')


def generate_folder_summary(folder_path: str) -> Dict:
    """
    Generate a detailed summary of all files in a folder.
    
    Args:
        folder_path: Path to the folder to analyze
        
    Returns:
        Dictionary containing folder information and file details
    """
    try:
        folder = Path(folder_path)
        if not folder.exists():
            raise FileNotFoundError(f"Folder does not exist: {folder_path}")
        
        if not folder.is_dir():
            raise NotADirectoryError(f"Path is not a directory: {folder_path}")
        
        # Get absolute path
        absolute_path = str(folder.resolve())
        
        # List files
        file_names = list_files_in_folder(folder_path)
        
        # Collect detailed information about each file
        files_info = []
        total_size = 0
        file_types = {}
        
        for file_name in file_names:
            file_path = folder / file_name
            try:
                size = get_file_size(str(file_path))
                extension = get_file_extension(file_name)
                file_type = get_file_type(extension)
                
                file_info = {
                    'name': file_name,
                    'size': size,
                    'size_mb': round(size / (1024 * 1024), 2),
                    'extension': extension,
                    'type': file_type
                }
                files_info.append(file_info)
                
                total_size += size
                
                # Count by type
                if file_type not in file_types:
                    file_types[file_type] = []
                file_types[file_type].append(file_name)
                
            except Exception as e:
                print(f"Warning: Could not get info for {file_name}: {e}")
        
        summary = {
            'folder_path': folder_path,
            'absolute_path': absolute_path,
            'total_files': len(files_info),
            'total_size_bytes': total_size,
            'total_size_mb': round(total_size / (1024 * 1024), 2),
            'files': files_info,
            'files_by_type': file_types
        }
        
        return summary
        
    except Exception as e:
        raise RuntimeError(f"Error generating folder summary: {e}")


def format_summary_text(summary: Dict) -> str:
    """Format the folder summary as text for OpenAI."""
    text = f"Folder Analysis Summary\n"
    text += f"=" * 60 + "\n"
    text += f"Folder Path: {summary['folder_path']}\n"
    text += f"Absolute Path: {summary['absolute_path']}\n"
    text += f"Total Files: {summary['total_files']}\n"
    text += f"Total Size: {summary['total_size_mb']} MB ({summary['total_size_bytes']} bytes)\n\n"
    
    text += f"Files by Type:\n"
    for file_type, files in summary['files_by_type'].items():
        text += f"  {file_type}: {len(files)} file(s)\n"
    
    text += f"\nDetailed File List:\n"
    for file_info in summary['files']:
        text += f"  - {file_info['name']}\n"
        text += f"    Type: {file_info['type']}, Extension: {file_info['extension']}, "
        text += f"Size: {file_info['size_mb']} MB\n"
    
    return text


def get_dsl_specification() -> str:
    """Get the DSL specification text."""
    dsl_spec = """
File Manager DSL Specification:

Commands:
1. LIST <folder_path> - List all files in a folder
2. NAME <file_path> - Get file name from path
3. SIZE <file_path> - Get file size in bytes
4. RENAME <old_path> <new_name> - Rename a file
5. CREATE <folder_path> - Create a new folder
6. FOLDER_RENAME <old_path> <new_name> - Rename a folder
7. MOVE <source_path> <destination_path> - Move a file

Syntax Rules:
- One command per line
- Comments start with #
- Commands are case-insensitive
- Paths with spaces should be quoted

Example:
CREATE documents
CREATE images
MOVE file1.pdf documents/
MOVE photo.jpg images/
"""
    return dsl_spec


def call_openai_api(folder_summary_text: str, dsl_spec: str, folder_path: str, api_key: str = None) -> str:
    """
    Call OpenAI API to generate DSL code for organizing files.
    
    Args:
        folder_summary_text: Text summary of folder contents
        dsl_spec: DSL specification
        folder_path: Base folder path to use in DSL commands
        api_key: OpenAI API key (if None, reads from OPENAI_API_KEY env var)
        
    Returns:
        Generated DSL code as string
    """
    
    # Get API key
    if api_key is None:
        api_key = os.getenv('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OpenAI API key not found. Set OPENAI_API_KEY environment variable or pass api_key parameter.")
    
    # Create OpenAI client
    client = OpenAI(api_key=api_key)
    
    # Construct prompt
    prompt = f"""You are a file organization assistant. Given a folder with files, generate DSL code to organize the files into appropriate folders based on their file types or content.

{folder_summary_text}

{dsl_spec}

Based on the file information above, generate DSL code that:
1. Creates appropriate folders for different file types (e.g., documents, images, videos, etc.)
2. Moves files into the appropriate folders based on their extensions/types
3. Uses the base folder path: {folder_path} in all the file and folder paths. 
4. All the file or folder paths in the DSL code should be the full absolute path. 

Important: All file paths in MOVE commands should use the base folder path. For example, if base folder is "my_folder" and file is "document.pdf", use "my_folder/document.pdf" as the source path.

Generate ONLY the DSL code, no explanations or markdown formatting. Start with creating folders, then move files.
"""
    
    # Call OpenAI API
    print("Calling OpenAI API...")
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # Using a cost-effective model
        messages=[
            {"role": "system", "content": "You are a file organization assistant that generates DSL code for organizing files. Always return only valid DSL code without markdown formatting or explanations."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.3,
        max_tokens=2000
    )
    
    # Extract DSL code from response
    dsl_code = response.choices[0].message.content.strip()
    
    # Remove markdown code blocks if present
    if dsl_code.startswith("```"):
        lines = dsl_code.split('\n')
        # Remove first line (```dsl or ```)
        if lines[0].startswith('```'):
            lines = lines[1:]
        # Remove last line if it's just ```
        if lines and lines[-1].strip() == '```':
            lines = lines[:-1]
        dsl_code = '\n'.join(lines).strip()
    
    return dsl_code


def main():
    """Main function for the file organizer program."""
    print("=" * 60)
    print("File Organizer - AI-Powered File Organization")
    print("=" * 60)
    print()
    
    # Step 1: Get folder name from user
    folder_path = input("Enter the base folder path to organize: ").strip()
    
    if not folder_path:
        print("Error: Folder path cannot be empty.")
        sys.exit(1)
    
    # Step 2: Generate folder summary
    print(f"\nAnalyzing folder: {folder_path}")
    print("-" * 60)
    
    try:
        summary = generate_folder_summary(folder_path)
        summary_text = format_summary_text(summary)
        
        print(summary_text)
        
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)
    
    # Step 3: Call OpenAI API
    print("\n" + "=" * 60)
    print("Generating organization plan with OpenAI...")
    print("=" * 60)
    
    try:
        dsl_spec = get_dsl_specification()
        dsl_code = call_openai_api(summary_text, dsl_spec, folder_path)
        
        print("\nGenerated DSL Code:")
        print("-" * 60)
        print(dsl_code)
        print("-" * 60)
        
    except Exception as e:
        print(f"Error calling OpenAI API: {e}")
        sys.exit(1)
    
    # Step 4: Ask for user confirmation
    print("\n" + "=" * 60)
    response = input("Do you want to execute this DSL code? (yes/no): ").strip().lower()
    
    if response not in ['yes', 'y']:
        print("Execution cancelled.")
        sys.exit(0)
    
    # Step 5: Execute DSL code
    print("\n" + "=" * 60)
    print("Executing DSL code...")
    print("=" * 60)
    
    try:
        executor = DSLExecutor(verbose=True)
        executor.execute(dsl_code)
        
        print("\n" + "=" * 60)
        print("File organization complete!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\nError executing DSL code: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()


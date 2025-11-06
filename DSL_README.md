# File Manager DSL Documentation

## Overview

The File Manager DSL (Domain-Specific Language) is a simple, concise language for performing file and folder management operations. Each line contains exactly one command that corresponds to a function in the file manager module.

## Language Syntax

### General Rules
- One command per line
- Commands are case-insensitive (automatically converted to uppercase)
- Comments start with `#` and can be on their own line or at the end of a command line
- Empty lines are ignored
- Paths with spaces can be enclosed in quotes: `"path with spaces"`
- Arguments are separated by spaces

### Available Commands

#### 1. LIST - List all files in a folder
```
LIST <folder_path>
```
**Description:** Lists all files (not folders) in the specified folder.  
**Returns:** List of file names  
**Example:**
```
LIST test_folder
LIST ./my_folder
```

#### 2. NAME - Get file name
```
NAME <file_path>
```
**Description:** Extracts and returns the file name from a full file path.  
**Returns:** File name (without directory path)  
**Example:**
```
NAME test_folder/document.txt
NAME /path/to/file.txt
```

#### 3. SIZE - Get file size
```
SIZE <file_path>
```
**Description:** Returns the size of a file in bytes.  
**Returns:** File size as integer  
**Example:**
```
SIZE test_folder/document.txt
SIZE ./my_file.txt
```

#### 4. RENAME - Rename a file
```
RENAME <old_path> <new_name>
```
**Description:** Renames a file while keeping it in the same directory.  
**Parameters:**
- `old_path`: Current full path to the file
- `new_name`: New name for the file (without directory path)
**Returns:** New full path of the renamed file  
**Example:**
```
RENAME test_folder/old_file.txt new_file.txt
RENAME ./document.txt renamed_document.txt
```

#### 5. CREATE - Create a new folder
```
CREATE <folder_path>
```
**Description:** Creates a new folder at the specified path. Parent directories are created if needed.  
**Returns:** Path of the created folder  
**Example:**
```
CREATE test_folder
CREATE ./my_folder/subfolder
CREATE /path/to/new_folder
```

#### 6. FOLDER_RENAME - Rename a folder
```
FOLDER_RENAME <old_path> <new_name>
```
**Description:** Renames a folder while keeping it in the same parent directory.  
**Parameters:**
- `old_path`: Current full path to the folder
- `new_name`: New name for the folder (without directory path)
**Returns:** New full path of the renamed folder  
**Example:**
```
FOLDER_RENAME test_folder/subfolder renamed_subfolder
FOLDER_RENAME ./old_folder new_folder
```

#### 7. MOVE - Move a file
```
MOVE <source_path> <destination_path>
```
**Description:** Moves a file from one path to another. The destination can be a directory or a full file path.  
**Parameters:**
- `source_path`: Current full path to the file
- `destination_path`: Destination path (can be a directory or file path)
**Returns:** Final path of the moved file  
**Example:**
```
MOVE test_folder/file.txt test_folder/subfolder/
MOVE ./source.txt ./destination.txt
MOVE test_folder/document.txt test_folder/backup/renamed_doc.txt
```

## Usage

### Running DSL Files

Execute a DSL file using the executor:

```bash
python dsl_executor.py <dsl_file>
```

**Example:**
```bash
python dsl_executor.py example.dsl
python dsl_executor.py demo.dsl
```

### Using the DSL Executor in Python

You can also use the DSL executor programmatically:

```python
from dsl_executor import DSLExecutor

executor = DSLExecutor(verbose=True)

# Execute from a string
code = """
CREATE test_folder
LIST test_folder
"""
results = executor.execute(code)

# Execute from a file
results = executor.execute_file("example.dsl")
```

## Example DSL Script

```dsl
# Create a test folder structure
CREATE my_project
CREATE my_project/src
CREATE my_project/docs
CREATE my_project/data

# List files in main folder
LIST my_project

# After creating files, you can:
# NAME my_project/document.txt
# SIZE my_project/document.txt
# RENAME my_project/document.txt readme.txt
# MOVE my_project/readme.txt my_project/docs/
# FOLDER_RENAME my_project/docs documentation
```

## Error Handling

The DSL executor will:
- Report syntax errors (unknown commands, wrong number of arguments)
- Report runtime errors from file operations (file not found, already exists, etc.)
- Stop execution on the first error encountered
- Display line numbers where errors occur

## Notes

- The DSL does not have a command to create files (only folders). Files must exist before operations like NAME, SIZE, RENAME, or MOVE can be performed on them.
- Paths can be relative (e.g., `./folder`) or absolute (e.g., `/path/to/folder`)
- Commands are executed sequentially, one at a time
- Results are displayed automatically when `verbose=True` (default)


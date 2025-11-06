# Complete demonstration of all DSL commands
# This creates files and folders, then performs operations on them

# Step 1: Create main folder
CREATE demo_folder

# Step 2: Create a subfolder
CREATE demo_folder/docs

# Step 3: Create another subfolder
CREATE demo_folder/data

# Step 4: List files in main folder (should be empty)
LIST demo_folder

# Note: For file operations, we need files to exist
# In a real scenario, you would create files first, then:
# - Use NAME to get file names
# - Use SIZE to get file sizes  
# - Use RENAME to rename files
# - Use MOVE to move files between folders
# - Use FOLDER_RENAME to rename folders

# Example operations (commented out - uncomment after creating files):
# NAME demo_folder/document.txt
# SIZE demo_folder/document.txt
# RENAME demo_folder/document.txt new_document.txt
# MOVE demo_folder/new_document.txt demo_folder/docs/
# FOLDER_RENAME demo_folder/docs documents

# Final listing
LIST demo_folder


# File Manager DSL Example
# This file demonstrates all available commands

# Create a test folder
CREATE dsl_test_folder

# List files in the folder (will be empty initially)
LIST dsl_test_folder

# Create some test files manually (we'll use Python to create them first)
# For demonstration, we'll assume files exist after creation

# Get the name of a file
# NAME dsl_test_folder/test.txt

# Get the size of a file
# SIZE dsl_test_folder/test.txt

# Rename a file
# RENAME dsl_test_folder/test.txt renamed_test.txt

# Create a subfolder
CREATE dsl_test_folder/subfolder

# Rename a folder
FOLDER_RENAME dsl_test_folder/subfolder renamed_subfolder

# Move a file (example - would need file to exist first)
# MOVE dsl_test_folder/file.txt dsl_test_folder/renamed_subfolder/

# List files again
LIST dsl_test_folder


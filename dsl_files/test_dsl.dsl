# Test DSL Script - Demonstrates all operations
# This script assumes files are created first (see test_dsl_with_setup.py)

# Create folder structure
CREATE dsl_test
CREATE dsl_test/documents
CREATE dsl_test/backup

# List files (will be empty initially)
LIST dsl_test

# After files are created, demonstrate file operations:
# Get file name
NAME dsl_test/file1.txt

# Get file size  
SIZE dsl_test/file1.txt

# Rename a file
RENAME dsl_test/file1.txt renamed_file1.txt

# Move a file
MOVE dsl_test/file2.txt dsl_test/documents/

# Rename a folder
FOLDER_RENAME dsl_test/documents docs

# List files again
LIST dsl_test
LIST dsl_test/docs


"""
Test script that creates files/folders and then runs DSL commands on them.
This demonstrates the complete workflow.
"""

from pathlib import Path
from dsl_executor import DSLExecutor

# Setup: Create test files
print("Setting up test files...")
test_folder = Path("dsl_test")

# Clean up if exists
if test_folder.exists():
    import shutil
    shutil.rmtree(test_folder)

# Create folder and files
test_folder.mkdir()
(test_folder / "file1.txt").write_text("This is file 1 content")
(test_folder / "file2.txt").write_text("This is file 2 with more content")
(test_folder / "file3.txt").write_text("File 3")

print("Test files created!\n")

# Now run DSL commands
dsl_code = """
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

# List files
LIST dsl_test
LIST dsl_test/docs
"""

executor = DSLExecutor(verbose=True)
print("=" * 60)
print("Executing DSL Commands")
print("=" * 60)
executor.execute(dsl_code)

print("\n" + "=" * 60)
print("Test complete! Check the 'dsl_test' folder to verify results.")
print("=" * 60)





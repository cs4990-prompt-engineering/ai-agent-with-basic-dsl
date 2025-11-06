"""
Domain-Specific Language (DSL) Executor for File Manager
Simple language to execute file management operations.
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


class DSLExecutor:
    """Executes DSL commands for file management operations."""
    
    def __init__(self, verbose: bool = True):
        """
        Initialize the DSL executor.
        
        Args:
            verbose (bool): If True, print execution results
        """
        self.verbose = verbose
        self.commands = {
            'LIST': self._execute_list,
            'NAME': self._execute_name,
            'SIZE': self._execute_size,
            'RENAME': self._execute_rename_file,
            'CREATE': self._execute_create_folder,
            'FOLDER_RENAME': self._execute_rename_folder,
            'MOVE': self._execute_move,
        }
    
    def _execute_list(self, args: list) -> list:
        """Execute LIST command: LIST <folder_path>"""
        if len(args) != 1:
            raise ValueError("LIST command requires 1 argument: LIST <folder_path>")
        
        folder_path = args[0]
        result = list_files_in_folder(folder_path)
        
        if self.verbose:
            # Get the complete absolute path
            complete_path = str(Path(folder_path).resolve())
            print(f"LIST {folder_path}")
            print(f"  Folder: {complete_path}")
            print(f"  Result: Found {len(result)} file(s)")
            for file in result:
                print(f"    - {file}")
        
        return result
    
    def _execute_name(self, args: list) -> str:
        """Execute NAME command: NAME <file_path>"""
        if len(args) != 1:
            raise ValueError("NAME command requires 1 argument: NAME <file_path>")
        
        file_path = args[0]
        result = get_file_name(file_path)
        
        if self.verbose:
            print(f"NAME {file_path}")
            print(f"  Result: {result}")
        
        return result
    
    def _execute_size(self, args: list) -> int:
        """Execute SIZE command: SIZE <file_path>"""
        if len(args) != 1:
            raise ValueError("SIZE command requires 1 argument: SIZE <file_path>")
        
        file_path = args[0]
        result = get_file_size(file_path)
        
        if self.verbose:
            print(f"SIZE {file_path}")
            print(f"  Result: {result} bytes")
        
        return result
    
    def _execute_rename_file(self, args: list) -> str:
        """Execute RENAME command: RENAME <old_path> <new_name>"""
        if len(args) != 2:
            raise ValueError("RENAME command requires 2 arguments: RENAME <old_path> <new_name>")
        
        old_path = args[0]
        new_name = args[1]
        result = rename_file(old_path, new_name)
        
        if self.verbose:
            print(f"RENAME {old_path} {new_name}")
            print(f"  Result: {result}")
        
        return result
    
    def _execute_create_folder(self, args: list) -> str:
        """Execute CREATE command: CREATE <folder_path>"""
        if len(args) != 1:
            raise ValueError("CREATE command requires 1 argument: CREATE <folder_path>")
        
        folder_path = args[0]
        result = create_folder(folder_path)
        
        if self.verbose:
            print(f"CREATE {folder_path}")
            print(f"  Result: {result}")
        
        return result
    
    def _execute_rename_folder(self, args: list) -> str:
        """Execute FOLDER_RENAME command: FOLDER_RENAME <old_path> <new_name>"""
        if len(args) != 2:
            raise ValueError("FOLDER_RENAME command requires 2 arguments: FOLDER_RENAME <old_path> <new_name>")
        
        old_path = args[0]
        new_name = args[1]
        result = rename_folder(old_path, new_name)
        
        if self.verbose:
            print(f"FOLDER_RENAME {old_path} {new_name}")
            print(f"  Result: {result}")
        
        return result
    
    def _execute_move(self, args: list) -> str:
        """Execute MOVE command: MOVE <source_path> <destination_path>"""
        if len(args) != 2:
            raise ValueError("MOVE command requires 2 arguments: MOVE <source_path> <destination_path>")
        
        source_path = args[0]
        destination_path = args[1]
        result = move_file(source_path, destination_path)
        
        if self.verbose:
            print(f"MOVE {source_path} {destination_path}")
            print(f"  Result: {result}")
        
        return result
    
    def _parse_line(self, line: str) -> tuple:
        """
        Parse a single line of DSL code.
        
        Args:
            line (str): Line of DSL code
            
        Returns:
            tuple: (command, args) or (None, None) for empty/comments
        """
        # Remove leading/trailing whitespace
        line = line.strip()
        
        # Skip empty lines and comments
        if not line or line.startswith('#'):
            return None, None
        
        # Split into command and arguments
        parts = line.split()
        if not parts:
            return None, None
        
        command = parts[0].upper()
        args = parts[1:] if len(parts) > 1 else []
        
        # Handle quoted strings (for paths with spaces)
        parsed_args = []
        i = 0
        while i < len(args):
            arg = args[i]
            if arg.startswith('"') and not arg.endswith('"'):
                # Multi-word quoted string
                quoted_arg = [arg[1:]]  # Remove opening quote
                i += 1
                while i < len(args) and not args[i].endswith('"'):
                    quoted_arg.append(args[i])
                    i += 1
                if i < len(args):
                    quoted_arg.append(args[i][:-1])  # Remove closing quote
                    parsed_args.append(' '.join(quoted_arg))
                else:
                    parsed_args.append(' '.join(quoted_arg))
            elif arg.startswith('"') and arg.endswith('"'):
                # Single-word quoted string
                parsed_args.append(arg[1:-1])
            else:
                parsed_args.append(arg)
            i += 1
        
        return command, parsed_args
    
    def execute(self, code: str) -> list:
        """
        Execute DSL code.
        
        Args:
            code (str): DSL code as a string (can be multiline)
            
        Returns:
            list: List of results from each command execution
        """
        lines = code.split('\n')
        results = []
        
        for line_num, line in enumerate(lines, start=1):
            command, args = self._parse_line(line)
            
            if command is None:
                continue
            
            if command not in self.commands:
                raise ValueError(f"Unknown command '{command}' at line {line_num}")
            
            try:
                result = self.commands[command](args)
                results.append(result)
            except Exception as e:
                error_msg = f"Error at line {line_num}: {e}"
                if self.verbose:
                    print(f"ERROR: {error_msg}")
                raise RuntimeError(error_msg) from e
        
        return results
    
    def execute_file(self, file_path: str) -> list:
        """
        Execute DSL code from a file.
        
        Args:
            file_path (str): Path to the DSL file
            
        Returns:
            list: List of results from each command execution
        """
        with open(file_path, 'r', encoding='utf-8') as f:
            code = f.read()
        
        return self.execute(code)


def main():
    """Main function to run DSL executor from command line."""
    if len(sys.argv) < 2:
        print("Usage: python dsl_executor.py <dsl_file>")
        print("\nDSL Commands:")
        print("  LIST <folder_path>")
        print("  NAME <file_path>")
        print("  SIZE <file_path>")
        print("  RENAME <old_path> <new_name>")
        print("  CREATE <folder_path>")
        print("  FOLDER_RENAME <old_path> <new_name>")
        print("  MOVE <source_path> <destination_path>")
        print("\nExample:")
        print("  CREATE test_folder")
        print("  LIST test_folder")
        sys.exit(1)
    
    dsl_file = sys.argv[1]
    
    if not Path(dsl_file).exists():
        print(f"Error: File '{dsl_file}' not found")
        sys.exit(1)
    
    executor = DSLExecutor(verbose=True)
    
    try:
        print("=" * 60)
        print(f"Executing DSL file: {dsl_file}")
        print("=" * 60)
        executor.execute_file(dsl_file)
        print("=" * 60)
        print("Execution complete!")
        print("=" * 60)
    except Exception as e:
        print(f"\nExecution failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()


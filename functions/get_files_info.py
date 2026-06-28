from google.genai import types

import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    target_dir = os.path.join(working_directory, directory)

    if not os.path.exists(target_dir):
        return f"Error: Directory '{directory}' does not exist"

    files = os.listdir(target_dir)
    result = []

    for f in files:
        full_path = os.path.join(target_dir, f)
        size = os.path.getsize(full_path)
        is_dir = os.path.isdir(full_path)
        result.append(f"{f} - {size} bytes - {'dir' if is_dir else 'file'}")

    return "\n".join(result)





schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the contents of a file within the working directory.",
    parameters={
        "type": types.Type.OBJECT,
        "properties": {
            "file_path": {
                "type": types.Type.STRING,
                "description": "Path to the file relative to the working directory."
            }
        },
        "required": ["file_path"]
    }
)

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file within the working directory and optionally passes command-line arguments.",
    parameters={
        "type": types.Type.OBJECT,
        "properties": {
            "file_path": {
                "type": types.Type.STRING,
                "description": "Path to the Python file relative to the working directory."
            },
            "args": {
                "type": types.Type.ARRAY,
                "items": {
                    "type": types.Type.STRING
                },
                "description": "Optional list of command-line arguments to pass to the Python script."
            }
        },
        "required": ["file_path"]
    }
)


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Creates a new file or overwrites an existing file with the provided content inside the working directory.",
    parameters={
        "type": types.Type.OBJECT,
        "properties": {
            "file_path": {
                "type": types.Type.STRING,
                "description": "Path to the file relative to the working directory."
            },
            "content": {
                "type": types.Type.STRING,
                "description": "The text content to write into the file."
            }
        },
        "required": ["file_path", "content"]
    }
)

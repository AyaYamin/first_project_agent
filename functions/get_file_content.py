import os
#from config import MAX_CHARS
MAX_CHARS = 10000

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        # Resolve absolute paths
        base_dir = os.path.abspath(working_directory)
        target_path = os.path.abspath(os.path.join(working_directory, file_path))

        # Security check: ensure file is inside working directory
        if os.path.commonpath([base_dir, target_path]) != base_dir:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        # Check file exists and is a regular file
        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        # Read file content (up to MAX_CHARS)
        with open(target_path, "r", encoding="utf-8") as f:
            content = f.read(MAX_CHARS)

            # Check if truncated
            extra = f.read(1)
            if extra:
                content += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters]'

        return content

    except Exception as e:
        return f"Error: {str(e)}"

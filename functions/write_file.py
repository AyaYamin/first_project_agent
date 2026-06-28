import os


def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        # Build absolute paths
        working_dir = os.path.abspath(working_directory)
        target_path = os.path.abspath(
            os.path.join(working_directory, file_path)
        )

        # Prevent writing outside the working directory
        if os.path.commonpath([working_dir, target_path]) != working_dir:
            return (
                f'Error: Cannot write to "{file_path}" '
                "as it is outside the permitted working directory"
            )

        # Don't allow writing to a directory
        if os.path.isdir(target_path):
            return (
                f'Error: Cannot write to "{file_path}" '
                "as it is a directory"
            )

        # Create parent directories if needed
        os.makedirs(os.path.dirname(target_path), exist_ok=True)

        # Write the file
        with open(target_path, "w") as f:
            f.write(content)

        return (
            f'Successfully wrote to "{file_path}" '
            f'({len(content)} characters written)'
        )

    except Exception as e:
        return f"Error: {e}"

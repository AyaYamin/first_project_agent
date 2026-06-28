import os
import subprocess


def run_python_file(
    working_directory: str,
    file_path: str,
    args: list[str] | None = None,
) -> str:
    try:
        abs_working_dir = os.path.abspath(working_directory)
        abs_file_path = os.path.abspath(
            os.path.join(working_directory, file_path)
        )

        # Prevent escaping the working directory
        if os.path.commonpath([abs_working_dir, abs_file_path]) != abs_working_dir:
            return (
                f'Error: Cannot execute "{file_path}" '
                "as it is outside the permitted working directory"
            )

        # Must exist and be a regular file
        if not os.path.isfile(abs_file_path):
            return (
                f'Error: "{file_path}" does not exist '
                "or is not a regular file"
            )

        # Only allow Python files
        if not abs_file_path.endswith(".py"):
            return (
                f'Error: "{file_path}" is not a Python file"'
            )

        command = ["python", abs_file_path]

        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=abs_working_dir,
            capture_output=True,
            text=True,
            timeout=30,
        )

        output = ""

        if result.returncode != 0:
            output += f"Process exited with code {result.returncode}\n"

        if result.stdout:
            output += f"STDOUT:\n{result.stdout}"

        if result.stderr:
            output += f"STDERR:\n{result.stderr}"

        if not result.stdout and not result.stderr:
            output += "No output produced"

        return output.rstrip()

    except Exception as e:
        return f"Error: executing Python file: {e}"

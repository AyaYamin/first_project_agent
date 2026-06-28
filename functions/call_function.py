from collections.abc import Callable
from google.genai import types

# import your actual functions
from .get_file_content import get_file_content
from .get_files_info import get_files_info
from .write_file import write_file
from .run_python_file import run_python_file


function_map: dict[str, Callable[..., str]] = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "write_file": write_file,
    "run_python_file": run_python_file,
}


def call_function(
    function_call: types.FunctionCall, verbose: bool = False
) -> types.Content:

    function_name = function_call.name or ""

    # ---- logging ----
    if verbose:
        print(f"Calling function: {function_name}({function_call.args})")
    else:
        print(f" - Calling function: {function_name}")

    # ---- unknown function guard ----
    if function_name not in function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )

    # ---- args handling ----
    args = dict(function_call.args) if function_call.args else {}

    # force working directory
    args["working_directory"] = "./calculator"

    # ---- execute function ----
    function_result = function_map[function_name](**args)

    # ---- return tool response ----
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},
            )
        ],
    )

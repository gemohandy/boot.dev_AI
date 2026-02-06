from functions import get_files_info
from functions import get_file_content
from functions import write_file
from functions import run_python_file
from google import genai
from google.genai import types

available_functions = types.Tool(
    function_declarations=[get_files_info.schema_get_files_info,
                           get_file_content.schema_get_files_content, 
                           write_file.schema_write_file, 
                           run_python_file.schema_run_python_file
                           ]
)

function_map = {
    "get_file_content": get_file_content.get_file_content,
    "get_files_info": get_files_info.get_files_info,
    "write_file": write_file.write_file,
    "run_python_file": run_python_file.run_python_file
}

def call_function(func, verbose=False):
    if verbose:
        print(f"Calling function: {func.name}({func.args})")
    else:
        print(f"Calling function: {func.name}")
    function_name = func.name or ""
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
    
    safe_args = dict(func.args) if func.args else {}
    safe_args["working_directory"] = "./calculator"
    result = function_map[function_name](**safe_args)
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result},
            )
        ],
    )
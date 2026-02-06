import os
from config import MAX_CHARS
from google import genai
from google.genai import types

schema_get_files_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves the contents of a file specified relative to the working directory, up to a limit of 10000 characters.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "filename": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read the contents of, relative to the working directory.",
            ),
        },
        required=["filename"]
    ),
)

def get_file_content(working_directory, filename="."):
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, filename))
        valid_target_dir = os.path.commonpath([abs_path, target_file]) == abs_path
        if not(valid_target_dir):
            return f'Error: Cannot read "{filename}" as it is outside the permitted working directory'
        try:
            assert os.path.isfile(target_file)
        except Exception:
            return f'Error: "{filename}" not found or is not a regular file.'
        file = open(target_file)
        content = file.read(MAX_CHARS)
        if file.read(1):
            content += f'[...File "{filename} truncated at {MAX_CHARS} characters]'
        return content
    except Exception as e:
        return f'Error: Could not read file {filename}: {repr(e)}'
 
import os
from google import genai
from google.genai import types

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

def get_files_info(working_directory, directory="."):
    try:
        abs_path = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_path, directory))
        valid_target_dir = os.path.commonpath([abs_path, target_dir]) == abs_path
        if not(valid_target_dir):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        try:
            assert os.path.isdir(target_dir)
        except Exception:
            return f'Error: "{directory}" is not a directory'
        contents = os.listdir(target_dir)
        outstring = ""
        for filename in contents:
            full_filename = os.path.normpath(os.path.join(target_dir, filename))
            is_dir = os.path.isdir(full_filename)
            bytes = os.path.getsize(full_filename)
            outstring += f" - {filename}: file_size={bytes} bytes, is_dir={is_dir}\n"
        return outstring
    except Exception as e:
        return f'Error: Could not get info on {directory} directory: {repr(e)}'


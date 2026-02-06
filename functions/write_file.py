import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes a file specified relative to the working directory, creating any directories specified in the path if they don't already exist. If the file already exists, the new content overwrites everything.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "filename": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file. Default value is an empty string, resulting in the file existing but being empty."
            )
        },
        required=["filename"]
    ),
)


def write_file(working_directory, filename, content=""):
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, filename))
        valid_target = os.path.commonpath([abs_path, target_file]) == abs_path
        if not(valid_target):
            return f'Error: Cannot write to "{filename}" as it is outside the permitted working directory'
        if os.path.isdir(target_file):
            return f'Error: Cannot write to "{filename}" as it is a directory'
        directory = os.path.dirname(target_file)
        os.makedirs(directory, exist_ok=True)

        file = open(target_file, mode="w")
        file.write(content)
        return f'Successfully wrote to "{filename}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: Could not write file {filename}: {repr(e)}'
 

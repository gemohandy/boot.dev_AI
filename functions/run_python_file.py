import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file located within the working directory, potentially with extra arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "filename": types.Schema(
                type=types.Type.STRING,
                description="Path to the .py file to execute. Must end in .py in order to run successfully."
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="An array of strings to be provided as arguments to the .py file. If no value is provided, the .py file is executed without any arguments.",
            ),
        },
        required=["filename"]
    ),
)

def run_python_file(working_directory, filename, args=None):
    try:
        abs_path = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(abs_path, filename))
        valid_target = os.path.commonpath([abs_path, target_file]) == abs_path
        if not(valid_target):
            return f'Error: Cannot execute "{filename}" as it is outside the permitted working directory'
        try:
            assert os.path.isfile(target_file)
        except Exception:
            return f'Error: "{filename}" does not exist or is not a regular file.'
        if(filename[-3:] != ".py"):
            return f'Error: "{filename}" is not a Python file'
        command = ["python", target_file]
        if args != None:
            command.extend(args)
        process = subprocess.run(command, capture_output=True, cwd=abs_path, text=True, timeout=30)
        if process.returncode != 0:
            return f"Process exited with code {process.returncode}"
        elif process.stdout == "" and process.stderr == "":
            return "No output produced"
        else:
            return f'STDOUT: {process.stdout} \nSTDERR: {process.stderr}'
    except Exception as e:
        return f'Error: Could not execute file {filename}: {repr(e)}'

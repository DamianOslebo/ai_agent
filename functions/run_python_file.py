import os
import subprocess

from google import genai
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a python script with supplied optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path (including file name and ext) to the python script from, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                description="An array of command line string arguments to supply to the python script",
                items= types.Schema(
                    type=types.Type.STRING,
                ),
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):
    abs_dir = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(abs_dir, file_path))
    valid_target_dir = os.path.commonpath([abs_dir, target_file]) == abs_dir
    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file):
        return f'Error: "{file_path}" does not exist or is not a regular file'
    
    if file_path[-3:] != ".py":
        return f'Error: "{file_path}" is not a Python file'
    
    command = ["python", target_file]
    if args:
        command.append(args)

    result = ""
    try:
        cp = subprocess.run(command,capture_output=True,text=True,timeout=30)

        if cp.returncode:
            result += f"Process exited with code {cp.returncode}"

        if len(cp.stdout) == 0 and len(cp.stderr) == 0:
            result += f"No output produced"

        if len(cp.stdout) > 0:
            result += "STDOUT:" + cp.stdout
        
        if len(cp.stderr):
            result += "STDERR:" + cp.stderr

    except Exception as e:
        result = f"Error: executing Python file: {e}"
    
    return result
import os
from config import MAX_CHARS
from google import genai
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Retrieves and returns the string file content from the supplied file on the file_path",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path (including file name) to the file, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    abs_dir = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(abs_dir, file_path))
    valid_target_dir = os.path.commonpath([abs_dir, target_file]) == abs_dir
    if not valid_target_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    
    if not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    result = ""
    with open(target_file,"r") as f:
        result = f.read(MAX_CHARS)
        # After reading the first MAX_CHARS...
        if f.read(1):
            result += f'[\n\n...File "{file_path}" truncated at {MAX_CHARS} characters]'
    
    return result
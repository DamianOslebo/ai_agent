import os
from google import genai
from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes textual string data to supplied file",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        required=["file_path","content"],
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path (including file name) of the file to write to, relative to the working directory (default is the working directory itself), directories will be created if they do not exist",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the supplied file, will overwrite all previously written content in the file",
            ),
        },
    ),
)

def write_file(working_directory, file_path, content):
    abs_dir = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(abs_dir, file_path))
    valid_target_dir = os.path.commonpath([abs_dir, target_file]) == abs_dir
    if not valid_target_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    if os.path.isdir(target_file):
        return f'Error: Cannot write to "{target_file}" as it is a directory'
    
    if not os.path.isdir(os.path.dirname(target_file)):
        os.makedirs(os.path.dirname(target_file),exist_ok=True)

    with open(target_file,"w") as f:
        f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
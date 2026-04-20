import os, config
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="read the contents of a specified file",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="specified file path",
            ),
        },
    ),
)

def get_file_content(working_directory, file_path):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        #set the working directory as a variable for reference and then combine with the absolute path.

        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        #return a true/false flag for the validity of the path

        if not valid_target_file:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file, "r") as f:
            content = f.read(config.MAX_CHARS)
        
            if f.read(1):
                content += f'[...File  "{file_path}" truncated at {config.MAX_CHARS} characters]'

            return content

    except Exception as e:
        return f"Error: {e}"    

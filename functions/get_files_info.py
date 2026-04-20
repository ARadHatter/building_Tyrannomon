import os
from google.genai import types
#goal: make a function to interpret the contents of an input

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
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        #set the working directory as a variable for reference and then combine with the absolute path.

        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        #return a true/false flag for the validity of the path

        if not valid_target_dir:
            return(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
    
        if not os.path.isdir(target_dir):
            return(f'Error: "{directory}" is not a directory')

        files_list = []

        for name in os.listdir(target_dir):
            file_name = os.path.join(target_dir, name)
            file_size = os.path.getsize(file_name)
            dir_status = os.path.isdir(file_name)
            files_list.append(f'- {name}: file_size={file_size} bytes, is_dir={dir_status}')
        list_text = "\n".join(files_list)
        return list_text
    
    except Exception as e:
        return f"Error: {e}"
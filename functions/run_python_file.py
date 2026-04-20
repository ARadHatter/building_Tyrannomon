import os, subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="runs/executes python script and returns the output",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="specified file path, relative to the working directory",
            ),

            "args": types.Schema(
                type=types.Type.ARRAY,
                description="optional arguments for the requested python function",
                items=types.Schema(
                    type=types.Type.STRING,
                )
            ),
        },
    ),
)

def run_python_file(working_directory, file_path, args=None):

    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_file = os.path.normpath(os.path.join(working_dir_abs, file_path))
        #establish boundaries for the valid working directory

        valid_target_file = os.path.commonpath([working_dir_abs, target_file]) == working_dir_abs
        #set a boolean for the validity of the file path within the established boundary

        if not valid_target_file:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
            #raise an error if the target file is outside of permitted scope

        if not os.path.isfile(target_file):
            return f'Error: "{file_path}" does not exist or is not a regular file'
            #raise and error if the target file is a directory or does not exist

        if not target_file.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
            #check the file type and raise an error if the file is not a .py format

        command = ["python", target_file]
        if args:
            command.extend(args)

        task_result = subprocess.run(command, capture_output=True, cwd=working_dir_abs, text=True, timeout=30)
        
        output_string=[]
        
        if task_result.returncode != 0:
            output_string.append(f'Process exited with code {task_result.returncode}')

        if not task_result.stdout and not task_result.stderr:
            output_string.append(f'No output produced')

        if task_result.stdout:
            output_string.append(f'STDOUT:\n{task_result.stdout}')

        if task_result.stderr:
            output_string.append(f'STDERR:\n{task_result.stderr}')

        return "\n".join(output_string)       


    except Exception as e:
        return f"Error: executing Python file: {e}"
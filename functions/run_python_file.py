import os
import subprocess

def run_python_file(working_directory: str, file_path: str, args: list[str] | None = None) -> str:
    working_directory_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_directory_path, file_path))
    valid_target_dir = os.path.commonpath([working_directory_path, target_file]) == working_directory_path

    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

    is_file = os.path.isfile(target_file)

    if not is_file:
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not target_file.endswith('.py'):
        return f'Error: "{file_path}" is not a Python file'

    command = ["python", target_file]
    if args:
        command.extend(args)

    x = subprocess.run(command, capture_output=True, text=True, timeout=30)

    output = ""

    if not x.returncode == 0:
        output = output + f'Process exited with code {x.returncode}\n'

    if x.stdout == "" and x.stderr == "":
        output = output + f'No output produced\n'

    output = output + f'STDOUT: {x.stdout}\nSTDERR: {x.stderr}\n'

    return output

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Execute a Python 3 (.py) file, returning the output from the interpreter",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the Python file to execute",
                },
                "args": {
                    "type": "list",
                    "description": "A list of strings of optional arguments to include with execution",
                },
            },
        },

    },
}

import os

MAX_CHARS = 10000

def write_file(working_directory: str, file_path: str, content: str) -> str:
    working_directory_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_directory_path, file_path))
    valid_target_dir = os.path.commonpath([working_directory_path, target_file]) == working_directory_path

    if not valid_target_dir:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    is_dir = os.path.isdir(target_file)

    if is_dir:
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    #os.makedirs(file_path, exist_ok=True)

    with open(target_file, 'w') as f:
        contents = f.write(content)

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Write data to a file.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to be written, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "The content to be written to the specified file",
                },
            },
        },
    },
}

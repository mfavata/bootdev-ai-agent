import os

MAX_CHARS = 10000

def get_file_content(working_directory: str, file_path: str) -> str:
    working_directory_path = os.path.abspath(working_directory)
    target_file = os.path.normpath(os.path.join(working_directory_path, file_path))
    valid_target_dir = os.path.commonpath([working_directory_path, target_file]) == working_directory_path

    if not valid_target_dir:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

    is_file = os.path.isfile(target_file)

    if not is_file:
        return f'Error: File not found or is not a regular file: "{file_path}"'

    with open(target_file, 'r') as f:
        contents = f.read(MAX_CHARS)

    if len(contents) == MAX_CHARS:
        contents += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'

    return contents

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads data from a file, up to 10,000 max characters",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file to read, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    working_directory_path = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_directory_path, directory))
    valid_target_dir = os.path.commonpath([working_directory_path, target_dir]) == working_directory_path

    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'
    #else:
    #    return f'Success: "{directory}" is within the working directory'

    target_content = []
    target_content.append(f'Result for {directory} directory:')

    dir_contents = os.listdir(target_dir)

    for item in dir_contents:
        item_path = os.path.join(target_dir, item)
        target_content.append(f'  - {item}: file_size={os.path.getsize(item_path)}, is_dir={os.path.isdir(item_path)}')

    return "\n".join(target_content)

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}

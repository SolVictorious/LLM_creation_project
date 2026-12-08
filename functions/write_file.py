import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
                    absolute_path = os.path.abspath(working_directory)
                    target_file = os.path.normpath(os.path.join(absolute_path, file_path))
                    valid_target_dir = os.path.commonpath([absolute_path, target_file]) == absolute_path
                    if valid_target_dir == False:
                        return  f'Error: Cannot write "{target_file}" as it is outside the permitted working directory'
                    elif os.path.isdir(target_file) == True:
                        return f'Error: Cannot write to "{target_file}" as it is a directory'
                    os.makedirs(os.path.dirname(target_file), exist_ok=True)
                    with open(target_file, "w") as f:
                        f.write(content)
                    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
                return f"Error: {e}"

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Writes text content to a file relative to the working directory. It creates the file and any missing parent directories, and overwrites the file if it already exists.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path of the file to write, relative to the working directory",
                },
                "content": {
                    "type": "string",
                    "description": "The text content to write to the file",
                },
            },
            "required": ["file_path", "content"],
        },
    },
}
                    
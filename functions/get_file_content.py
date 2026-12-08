import os
from config import MAX_CHARS
 
def get_file_content(working_directory: str, file_path: str) -> str:
    try:
                absolute_path = os.path.abspath(working_directory)
                target_file = os.path.normpath(os.path.join(absolute_path, file_path))
                valid_target_dir = os.path.commonpath([absolute_path, target_file]) == absolute_path
                if valid_target_dir == False:
                     return  f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
                elif os.path.isfile(target_file) == False:
                    return f'Error: File not found or is not a regular file: "{file_path}"'

                with open(target_file, "r") as f:
                    content = f.read(MAX_CHARS)
                    if f.read(1):                 
                         content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                    return content
    except Exception as e:
            return f"Error: {e}"

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Reads and returns the text content of a specified file, relative to the working directory. Long files are truncated.",
        "parameters": {
            "type": "object",
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path of the file to read, relative to the working directory",
                },
            },
            "required": ["file_path"],
        },
    },
}
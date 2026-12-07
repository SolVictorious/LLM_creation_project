import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
            absolute_path = os.path.abspath(working_directory)
            target_dirct = os.path.normpath(os.path.join(absolute_path, directory))
            valid_target_dir = os.path.commonpath([absolute_path, target_dirct]) == absolute_path
            if valid_target_dir == False:
                return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
            elif os.path.isdir(target_dirct) == False:
                return  f'Error: "{directory}" is not a directory'
            else:
                dir_list = os.listdir(target_dirct)
                response =[]
                for unit in dir_list:
                    try:
                        item_path = os.path.join(target_dirct, unit)
                        size = os.path.getsize(item_path)
                        is_dir = os.path.isdir(item_path)
                        response.append(f"- {unit}: file_size={size} bytes, is_dir={is_dir}")
                    except Exception as e:
                            return f"Error: {e}"
                return "\n".join(response)
            
                
    except Exception as e:
        return f"Error: {e}"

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

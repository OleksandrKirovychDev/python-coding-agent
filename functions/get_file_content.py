from pathlib import Path
from config import FILE_LIMIT_CHARS


def get_file_content(working_directory, file_path):
    try:
        work_dir = Path(working_directory).resolve()
        target_file = (work_dir / file_path).resolve()

        if not target_file.is_relative_to(work_dir):
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        
        if not target_file.is_file():
            return f'Error: File not found or is not a regular file: "{file_path}"'

        f = open(target_file)
        text = f.read()
        if len(text) > FILE_LIMIT_CHARS:
            return text[:FILE_LIMIT_CHARS] + f"[...File \"{file_path}\" truncated at {FILE_LIMIT_CHARS} characters]"

        return text
    except Exception as e:
        return f"Error: {e}"

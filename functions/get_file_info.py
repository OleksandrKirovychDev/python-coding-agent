import os
from pathlib import Path


def get_files_info(working_directory, directory="."):
    try:
        work_dir = Path(working_directory).resolve()
        target_dir = (work_dir / directory).resolve()

        if not target_dir.is_relative_to(work_dir):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        
        if not target_dir.is_dir():
            return f'Error: "{directory}" is not a directory'
        
        pathList = list(target_dir.iterdir())
        result_lines = []

        for path in pathList:
            file_name = path.name
            is_dir = path.is_dir()
            file_size = path.stat().st_size

            result_lines.append(
                f"- {file_name}: file_size={file_size} bytes, is_dir={is_dir}"
            )

        return "\n".join(result_lines)
    
    except Exception as e:
        return f"Error: {e}"
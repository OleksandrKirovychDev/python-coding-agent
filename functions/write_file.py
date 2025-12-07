from pathlib import Path
from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        work_dir = Path(working_directory).resolve()
        target_dir = (work_dir / file_path).resolve()

        if not target_dir.is_relative_to(work_dir):
            return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
        
        target_dir.parent.mkdir(parents=True, exist_ok=True)

        target_dir.write_text(content, encoding="utf-8")

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file within the working directory. Creates the file if it doesn't exist.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Content to write to the file",
            )
        },
        required=["file_path", "content"],
    ),
)

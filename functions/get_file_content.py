from pathlib import Path
from config import FILE_LIMIT_CHARS
from google.genai import types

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

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads and returns the first {FILE_LIMIT_CHARS} characters of the content from a specified file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file whose content should be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)

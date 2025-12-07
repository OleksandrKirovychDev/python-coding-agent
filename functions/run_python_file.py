from pathlib import Path
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    try:
        work_dir = Path(working_directory).resolve()
        target_file = (work_dir / file_path).resolve()

        if not target_file.is_relative_to(work_dir):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not target_file.is_file():
            return f'Error: File "{file_path}" not found.'
        
        if not target_file.name.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file.'
        
        try:
            commands = ["python3", target_file]

            if args:
                commands.extend(args)

            result = subprocess.run(
                commands,
                capture_output=True,
                text=True,
                timeout=30,
                cwd=work_dir,
            )

            output = []
            if result.stdout:
                output.append(f"STDOUT:\n{result.stdout}")
            if result.stderr:
                output.append(f"STDERR:\n{result.stderr}")

            if result.returncode != 0:
                output.append(f"Process exited with code {result.returncode}")

            return "\n".join(output) if output else "No output produced."

        except Exception as e:
            f"Error: executing Python file: {e}"

    except Exception as e:
        return f"Error: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file specified by file_path in a working directory, can be customized with args",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory.",
            ),
                       "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)

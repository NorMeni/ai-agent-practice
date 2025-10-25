import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
	name="run_python_file",
	description="Returns the output of the python file located at file_path with optional args arguments.",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="Path to the file to execute, relative to the working directory.",
			),
			"args": types.Schema(
				type=types.Type.ARRAY,
				items=types.Schema(type=types.Type.STRING),
				description="Optional command-line arguments to pass to the Python file.",
			),
		},
		required=["file_path"],
	),
)

def run_python_file(working_directory, file_path, args=[]):
	if args is None:
		args = []

	full_path = os.path.join(working_directory, file_path)
	absolute_path = os.path.abspath(full_path)
	dir_name = os.path.dirname(absolute_path)
	absolute_directory = os.path.abspath(working_directory)
	file_name = os.path.basename(absolute_path)

	if absolute_path == absolute_directory or absolute_path.startswith(absolute_directory + os.sep):
		pass
	else:
		return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

	if os.path.exists(absolute_path) and dir_name != "":
		pass
	else:
		return f'Error: File "{file_path}" not found.'

	if absolute_path.endswith(".py"):
		pass
	else:
		return f'Error: "{file_path}" is not a Python file.'

	try:
		process = subprocess.run(["python", file_name, *args], capture_output=True, cwd=working_directory, timeout=30, text=True)
		if process.stdout or process.stderr:
			result = f"STDOUT: {process.stdout} STDERR: {process.stderr}"
		else:
			return "No output produced."

		if process.returncode != 0:
			result +=  f" Process exited with code {process.returncode}"
		return result
	except Exception as e:
		return f"Error: executing Python file: {e}"

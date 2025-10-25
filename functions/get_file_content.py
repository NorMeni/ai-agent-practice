import os
from config import *
from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
	name="get_file_content",
	description="Returns up to the first 1000 characters of the target file located at file_path.",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="Path to the file to read, relative to the working directory.",
			),
		},
		required=["file_path"],
	),
)

def get_file_content(working_directory, file_path):
	full_path = os.path.join(working_directory, file_path)
	absolute_path = os.path.abspath(full_path)
	absolute_file = os.path.abspath(file_path)
	absolute_directory = os.path.abspath(working_directory)
	if absolute_path.startswith(absolute_directory):
		pass
	else:
		return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
	if os.path.isfile(absolute_path):
		pass
	else:
		return f'Error: File not found or is not a regular file: "{file_path}"'

	try:
		with open(absolute_path, "r") as f:
			files_content_string = f.read(MAX_CHARS)
			if f.read(1) == "":
				pass
			else:
				files_content_string += f'[...File "{file_path}" truncated at 10000 characters]'
		return files_content_string
	except Exception as e:
		return f"Error: {str(e)}"

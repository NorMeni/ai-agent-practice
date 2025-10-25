import os
from google.genai import types

schema_write_file = types.FunctionDeclaration(
	name="write_file",
	description="Writes content to file located at file_path.",
	parameters=types.Schema(
		type=types.Type.OBJECT,
		properties={
			"file_path": types.Schema(
				type=types.Type.STRING,
				description="Path to the file to write to, relative to the working directory.",
			),
			"content": types.Schema(
				type=types.Type.STRING,
				description="The string being written to the file.",
			),
		},
		required=["file_path", "content"],
	),
)


def write_file(working_directory, file_path, content):
	full_path = os.path.join(working_directory, file_path)
	absolute_path = os.path.abspath(full_path)
	dir_name = os.path.dirname(absolute_path)
	absolute_directory = os.path.abspath(working_directory)

	if absolute_path == absolute_directory or absolute_path.startswith(absolute_directory + os.sep):
		pass
	else:
		return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
	try:
		if os.path.exists(dir_name) and dir_name != "":
			pass
		else:
			os.makedirs(dir_name, exist_ok=True)

		with open(absolute_path, "w") as f:
			f.write(content)
		return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
	except Exception as e:
		return f"Error: {str(e)}"

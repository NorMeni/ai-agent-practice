import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
	name="get_files_info",
		description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
		parameters=types.Schema(
			type=types.Type.OBJECT,
			properties={
				"directory": types.Schema(
					type=types.Type.STRING,
					description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
				),
			},
		),
	)

def get_files_info(working_directory, directory="."):
	full_path = os.path.join(working_directory, directory)
	if not os.path.isdir(full_path):
		return 'Error: "{directory}" is not a directory'
	absolute_path = os.path.abspath(full_path)
	absolute_working = os.path.abspath(working_directory)

	if absolute_path == absolute_working or absolute_path.startswith(absolute_working + os.sep):
		pass
	else:
		return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

	if os.path.isdir(absolute_path):
		pass
	else:
		return f'Error: "{directory}" is not a directory'
	try:
		contents = os.listdir(absolute_path)
		result = ""
		for item in contents:
			item_path = os.path.join(absolute_path, item)
			size = os.path.getsize(item_path)
			is_dir = os.path.isdir(item_path)
			result += f"- {item}: file_size={size} bytes, is_dir={is_dir}\n"
		return result
	except Exception as e:
		return f"Error: {e}"

import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from call_function import call_function

def main():
	available_functions = types.Tool(
		function_declarations=[
			schema_get_files_info,
			schema_get_file_content,
			schema_run_python_file,
			schema_write_file
		]
	)

	system_prompt = """
	You are a helpful AI coding agent.
	When a user asks a question or makes a request, make a function call plan. You can perform the following operations:
	- List files and directories
	- Read file contents
	- Execute Python files with optional arguments
	- Write or overwrite files
	All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
	"""
	if len(sys.argv) < 2:
		print("No argument provided.")
		sys.exit(1)
	load_dotenv()
	api_key = os.environ.get("GEMINI_API_KEY")
	if not api_key:
		print("GEMINI_API_KEY is missing")
		return
	client = genai.Client(api_key=api_key)

	user_prompt = sys.argv[1]
	messages = [
		types.Content(role="user", parts=[types.Part(text=user_prompt)]),
]

	for i in range(0, 5):
		try:
			response = client.models.generate_content(
				model="gemini-2.0-flash-001", contents=messages, config=types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt),
			)
			if response.text != None:
				print(response.text)
				break
		except Exception as e:
			print(f"Error encountered: {e}")

	verbose_flag = (len(sys.argv) > 2 and sys.argv[2] == "--verbose")

	for item in response.candidates:
		messages.append(item.content)

	if response.function_calls and len(response.function_calls) > 0:
		for part in response.function_calls:
			result_content = call_function(part, verbose=verbose_flag)

			converted_message = types.Content(
				parts=[types.Part(text=str(result_content))],
				role="user"
			)
			messages.append(converted_message)

			if not result_content.parts or not hasattr(result_content.parts[0], "function_response"):
				raise RuntimeError("Missing function_response in tool content")

			resp = result_content.parts[0].function_response.response
			if resp is None:
				raise RuntimeError("Error, no response found.")

			if verbose_flag:
				print(f"-> {resp}")
	else:
		print(response.text)

	if (len(sys.argv) > 2 and sys.argv[2] == "--verbose"):
		usage = response.usage_metadata
		print(f"User prompt: {user_prompt}")
		print(f"Prompt tokens: {usage.prompt_token_count}")
		print(f"Response tokens: {usage.candidates_token_count}")

if __name__ == "__main__":
    main()

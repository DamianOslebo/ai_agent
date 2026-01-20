import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from config import RUN_LIMIT
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.run_python_file import schema_run_python_file
from functions.write_file import schema_write_file
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.write_file import write_file
from functions.run_python_file import run_python_file 

available_functions = types.Tool(
    function_declarations=[schema_get_files_info,schema_get_file_content,schema_write_file,schema_run_python_file],
)

def call_function(function_call, verbose=False):
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")
    
    function_map = {
    "get_file_content": get_file_content,
    "get_files_info": get_files_info,
    "write_file": write_file,
    "run_python_file": run_python_file,
    }

    function_name = function_call.name or ""
    if function_name not in function_map.keys():
        return types.Content(
                    role="tool",
                    parts=[
                    types.Part.from_function_response(
                        name=function_name,
                        response={"error": f"Unknown function: {function_name}"},)],)
    
    args = dict(function_call.args) if function_call.args else {}
    args["working_directory"]="./calculator"

    selected_function = function_map[function_name]
    function_result = selected_function(**args)
    
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": function_result},)],)

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    args = parser.parse_args()
    messages = [types.Content(
        role="user", parts=[types.Part(text=args.user_prompt)])]

    print("Hello from ai-agent!")
    
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    model = "gemini-2.5-flash"
    
    for _ in range(RUN_LIMIT):
        resp = client.models.generate_content(
            model=model,
            contents=messages,
            config=types.GenerateContentConfig(
                system_instruction=system_prompt,
                tools=[available_functions], 
                temperature=0)
        )
        if resp.usage_metadata == None:
            raise RuntimeError("An error occurred while trying to generate a response")
        
        if args.verbose:
            print(f"User prompt: {messages}")
            print(f"Prompt tokens: {resp.usage_metadata.prompt_token_count}")
            print(f"Response tokens: {resp.usage_metadata.candidates_token_count}")

        if resp.candidates != None:
            for candidate in resp.candidates:
                messages.append(candidate)

        try:
            if resp.function_calls:
                print("Function Calls")
                function_results = []
                for function_call in resp.function_calls:
                    function_call_result = call_function(function_call=function_call,verbose=True)
                    if len(function_call_result.parts) < 0:
                        raise Exception("Empty parts in function call response")
                    if function_call_result.parts[0].function_response == None:
                        raise Exception("Function response is empty")
                    if function_call_result.parts[0].function_response.response == None:
                        raise Exception("Function results are empty")
                    function_results.append(function_call_result.parts[0])
                    if args.verbose:
                        print(f"-> {function_call_result.parts[0].function_response.response}")
                messages.append(types.Content(role="user", parts=function_results))
            else:
                print("Final Response:")
                print(resp.text)
                return 0
        except Exception as e:
            print(e)
    print(f"Unable to close a response in {RUN_LIMIT} iterations")
    sys.exit(1)

if __name__ == "__main__":
    main()

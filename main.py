import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import argparse
from prompts import system_prompt
from call_function import available_functions
from call_function import call_function

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

if api_key is None:
    raise Exception("API Key Not Found")

client = genai.Client(api_key = api_key)
parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="User prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()
verbose = args.verbose
# Now we can access `args.user_prompt`
prompt = args.user_prompt
messages = [types.Content(role="user", parts=[types.Part(text = prompt)])]
maxed_loops = True
for _ in range(20):
    content = client.models.generate_content(model="gemini-2.5-flash", contents=messages, config = types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions]))
    if(content.usage_metadata is None):
        raise RuntimeError("Error with content")
    if len(content.candidates) > 0:
        for candidate in content.candidates:
            messages.append(candidate.content)
    if(verbose):
        print(f"User prompt: {prompt}")
        print(f"Prompt tokens: {content.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {content.usage_metadata.candidates_token_count}")
    if content.function_calls != None and len(content.function_calls) > 0:
        function_results = []
        for func in content.function_calls:
            function_call_result = call_function(func, verbose)
            if len(function_call_result.parts) == 0:
                raise Exception("Not enough parts in function call result!")
            if function_call_result.parts[0].function_response == None:
                raise Exception("No function response?")
            if function_call_result.parts[0].function_response.response == None:
                raise Exception("Empty response?")
            response = function_call_result.parts[0]
            function_results.append(response)
            if(verbose):
                print(f"-> {response}")
        messages.append(types.Content(role="user", parts=function_results))
    else:
        print("Response:")
        print(content.text)
        maxed_loops = False
        break
if maxed_loops:
    print("Error: Gemini seems to have gotten stuck in a loop. Or the task was too complex. Hard to say.")
    exit(1)

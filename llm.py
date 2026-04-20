from google.genai import types
import prompts
from call_function import available_functions, call_function

def generate_content(client, messages, verbose):
    response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents=messages,
    config=types.GenerateContentConfig(
        tools=[available_functions],
        system_instruction=prompts.system_prompt)
)
    #set gemini model version and handles passing the user response
    function_results = []

    if not response.usage_metadata:
        raise RuntimeError("Failed API Request")
    
    if verbose:
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}" )
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
    
    if not response.function_calls:
        print(f"Response: {response.text}")
    
    else:
        for function_call in response.function_calls:
            function_call_result = call_function(function_call)

            if not function_call_result.parts:
               raise Exception(f"parts list empty")

            if function_call_result.parts[0].function_response is None:
                raise Exception(f"no response found")

            if function_call_result.parts[0].function_response.response is None:
                raise Exception(f"no result found")

            function_results.append(function_call_result.parts[0])

            if verbose:
                print(f"-> {function_call_result.parts[0].function_response.response}")
    
    return response, function_results
            

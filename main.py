import os, argparse, sys
from dotenv import load_dotenv
from google.genai import types, Client
from llm import generate_content


def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    if api_key is None:
        raise RuntimeError("Verify API Key")
    #environment load and api establish

    client = Client(api_key=api_key)
    #genai related variables

    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()
    #argument parse creation

    messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
    #set message user tags
    
    if args.verbose:
        print(f"User prompt: {args.user_prompt}")
    #add print for verbose flag
    
    for i in range(20):
    #set a max number of iterations
        response, function_results = generate_content(client, messages, args.verbose)
        #calls generate content from helper function according to input
        
        if response.candidates:
            #check for the existence of a .candidate property

            for candidate in response.candidates:
                messages.append(candidate.content)
                #append the .content property of each candidate to the messages list

        messages.append(types.Content(role="user", parts=function_results))
        #append the function results to messages

        if not response.function_calls:
            break
            #set loop break if there are no more function call properties to handle
            
    else:
        print("Max iterations reached without final response")
        sys.exit(1)        

            

if __name__ == "__main__":
    main()

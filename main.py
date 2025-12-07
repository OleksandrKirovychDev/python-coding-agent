import os
import argparse
import sys
from google import genai
from google.genai import types
from dotenv import load_dotenv
from config import MAX_ITERS
from prompts import SYSTEM_PROMPT
from call_function import available_functions, call_function

def main():
    parser = argparse.ArgumentParser(description="Chatbot")
    parser.add_argument("user_prompt", type=str, help="User prompt")
    parser.add_argument(
        "--model",
        type=str,
        default="gemini-2.5-flash",
        help="Gemini model to use",
    )
    parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
    args = parser.parse_args()

    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")

    if api_key is None:
        raise RuntimeError("GEMINI_API_KEY not found")

    try:
        client = genai.Client(api_key=api_key)
        messages = [types.Content(role="user", parts=[types.Part(text=args.user_prompt)])]
        if args.verbose:
            print(f"User prompt: {args.user_prompt}\n")
        iters = 0
        while True:
            iters += 1
            if iters > MAX_ITERS:
                print(f"Maximum iterations ({MAX_ITERS}) reached.")
                sys.exit(1)

            try:
                final_response = generate_content(client=client, messages=messages, model=args.model, verbose=args.verbose)
                if final_response:
                    print("Final response:")
                    print(final_response)
                    break
            except Exception as e:
                print(f"Error in generate_content: {e}")


    except Exception as e:
        raise RuntimeError("Gemini api failed")

def generate_content(client, messages, model, verbose):
    response = client.models.generate_content(
        model=model,
        contents=messages,
        config=types.GenerateContentConfig(tools=[available_functions], system_instruction=SYSTEM_PROMPT)
    )
    metadata = response.usage_metadata

    if metadata is None:
        raise RuntimeError("No metadata from gemini")
    
    if verbose:
        print(f"Prompt tokens: {metadata.prompt_token_count}")
        print(f"Response tokens: {metadata.candidates_token_count}")
    
    if response.candidates:
        for candidate in response.candidates:
            function_call_content = candidate.content
            messages.append(function_call_content)

    if not response.function_calls:
        return response.text

    if not response.function_calls:
        print("Response:")
        print(response.text)
        return
    
    function_responses = []

    for function_call_part in response.function_calls:
        function_call_result = call_function(function_call_part, verbose)
        if (
            not function_call_result.parts
            or not function_call_result.parts[0].function_response
        ):
            raise Exception("empty function call result")
        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")
        function_responses.append(function_call_result.parts[0])

    if not function_responses:
        raise Exception("no function responses generated, exiting.")

    messages.append(types.Content(role="user", parts=function_responses))

if __name__ == "__main__":
    main()

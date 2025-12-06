import os
import argparse
from google import genai
from google.genai import types
from dotenv import load_dotenv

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
        generate_content(client, messages=messages, model=args.model, verbose=args.verbose)

    except Exception as e:
        raise RuntimeError("Gemini api failed")

def generate_content(client, messages, model, verbose):
    response = client.models.generate_content(model=model, contents=messages)
    metadata = response.usage_metadata
    if metadata is None:
        raise RuntimeError("No metadata from gemini")
    
    if verbose:
        print(f"User prompt: {messages}")
        print(f"Prompt tokens: {metadata.prompt_token_count}")
        print(f"Response tokens: {metadata.candidates_token_count}")
    print("\nResponse:")
    print(response.text)

if __name__ == "__main__":
    main()

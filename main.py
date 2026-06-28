import os
from dotenv import load_dotenv
from google import genai
import argparse
from google.genai import types
from google.genai.errors import ClientError

from prompts import system_prompt
from functions.call_function import call_function

from functions.get_files_info import (
    schema_get_files_info,
    schema_get_file_content,
    schema_write_file,
    schema_run_python_file,
)


def main():
    load_dotenv()

    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment")

    client = genai.Client(api_key=api_key)

    parser = argparse.ArgumentParser(description="Gemini CLI app")
    parser.add_argument("prompt")
    parser.add_argument("--verbose", action="store_true")
    args = parser.parse_args()

    messages = [
        types.Content(
            role="user",
            parts=[types.Part(text=args.prompt)]
        )
    ]

    print("🚀 Starting agent...\n")

    for i in range(20):
        print(f"\n🔁 Iteration {i + 1}")

        # ---------------- CALL MODEL ----------------
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=messages,
                config=types.GenerateContentConfig(
                    tools=[
                        types.Tool(
                            function_declarations=[
                                schema_get_files_info,
                                schema_get_file_content,
                                schema_write_file,
                                schema_run_python_file,
                            ]
                        )
                    ],
                    system_instruction=system_prompt,
                    temperature=0,
                ),
            )

        except ClientError as e:
            if "RESOURCE_EXHAUSTED" in str(e):
                print("❌ Quota exceeded. Stopping execution.")
                break
            raise
        except ServerError as e:
          print(f"⚠️ API temporarily unavailable (attempt {attempt+1}/3)")
          time.sleep(2)


        # ---------------- DEBUG RESPONSE ----------------
        print("📦 Response received")

        if not response:
            print("❌ Empty response, stopping.")
            return

        if args.verbose:
            print("\n--- RAW RESPONSE ---")
            print(response)

        # ---------------- STORE MODEL OUTPUT ----------------
        if response.candidates:
            for candidate in response.candidates:
                messages.append(candidate.content)

        # ---------------- FINAL RESPONSE CHECK ----------------
        if not response.function_calls:
            print("\n✅ Final response:\n")
            print(response.text or "[No text returned]")
            return

        # ---------------- TOOL CALLS ----------------
        tool_results = []

        for fc in response.function_calls:
            print(f"🛠 Calling tool: {fc.name}")

            result = call_function(fc, verbose=args.verbose)

            if not result.parts or not result.parts[0].function_response:
                raise Exception("Invalid function response structure")

            tool_results.append(result.parts[0])

            if args.verbose:
                print("➡ Tool output:", result.parts[0].function_response.response)

        # ---------------- FEED TOOL RESULTS BACK ----------------
        messages.append(
            types.Content(
                role="user",
                parts=tool_results
            )
        )

    print("\n❌ Reached max iterations without final response.")


if __name__ == "__main__":
    main()

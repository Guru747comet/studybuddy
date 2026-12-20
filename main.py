import os
import sys

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()
api_key = os.getenv("API_KEY")

if not api_key:
    print("Error: API_KEY not found. Please add it to your .env file.")
    sys.exit(1)

client = genai.Client(api_key=api_key)

subject = input("Enter the subject you want to study (e.g., Python, DBMS): ").strip()
if not subject:
    subject = "general studies"

SYSTEM_INSTRUCTION = (
    f"You are a helpful, friendly study assistant for a college student revising {subject}. "
    "Keep your answers clear, encouraging, and focused on the subject."
)


def ask_llm(prompt: str) -> str:
    """Send a prompt to Gemini and return its text reply."""
    try:
        response = client.models.generate_content(
            model="gemini-3.5-flash-lite",
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_INSTRUCTION,
            ),
        )
    except errors.APIError as error:
        return f"[Gemini API error]: {error}"

    if not response.text:
        return "[Gemini returned no text. Please try asking another question.]"
    return response.text


def main() -> None:
    print(f"\n--- StudyBuddy ({subject}) ---")
    print("Ask any study question! Type 'quit' to exit.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() == "quit":
            print("StudyBuddy: Happy studying! Goodbye.")
            break

        if not user_input:
            continue

        print("StudyBuddy: Thinking...")
        reply = ask_llm(user_input)
        print(f"\nStudyBuddy:\n{reply}\n")


if __name__ == "__main__":
    main()

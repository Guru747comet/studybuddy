import json
import os
import sys
from urllib.parse import urljoin

from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

from conversation import Conversation
from prompts import build_system_prompt, explain_concept, quiz_me, summarize_topic
from web_search import format_search_context, search_web, should_search_web

load_dotenv()
api_key = os.getenv("API_KEY")

if not api_key:
    print("Error: API_KEY not found. Please add it to your .env file.")
    sys.exit(1)

client = genai.Client(api_key=api_key)
MODEL_NAME = "gemini-3.5-flash-lite"


def ask_llm(messages: list[dict[str, str]]) -> str:
    """Send the system prompt and conversation history to Gemini."""
    system_instruction = next(
        (m["content"] for m in messages if m["role"] == "system"),
        None,
    )

    contents = [
        types.Content(
            role="model" if m["role"] == "assistant" else "user",
            parts=[types.Part(text=m["content"])],
        )
        for m in messages
        if m["role"] != "system"
    ]

    if not contents:
        raise ValueError("Conversation has no user messages to send.")

    try:
        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=contents,
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
            ),
        )
    except errors.APIError as error:
        raise RuntimeError(f"Gemini API error: {error}") from error
    except Exception as error:
        raise RuntimeError(f"Connection or client error: {error}") from error

    if not response.text:
        raise RuntimeError("Gemini returned no text. Please try asking another question.")
    return response.text


def print_help() -> None:
    print("\n--- StudyBuddy Commands ---")
    print("  /explain <topic>         Structured beginner explanation")
    print("  /quiz <topic> [count]    Practice quiz (default: 3 questions)")
    print("  /summarize <topic>       5-bullet revision cheat sheet")
    print("  /web <question>          Search the web and answer a question")
    print("  /history                 Check stored messages & system prompt count")
    print("  /save [filename]         Save chat history to JSON")
    print("  /load [filename]         Resume chat history from JSON")
    print("  /help                    Show commands")
    print("  quit                     Exit StudyBuddy")
    print("  (or type any question / follow-up directly)\n")


def show_history(convo: Conversation) -> None:
    msgs = convo.get_messages()
    sys_count = sum(1 for m in msgs if m["role"] == "system")
    chat_count = len(msgs) - sys_count
    print(
        f"\n[History] Total: {len(msgs)} | System prompts: {sys_count} "
        f"| Chat messages: {chat_count}/{convo.max_messages}"
    )
    for i, m in enumerate(msgs):
        preview = m["content"].replace("\n", " ")[:60]
        print(f"  {i}. [{m['role']}] {preview}...")
    print()


def main() -> None:
    convo = Conversation(
        system_prompt=build_system_prompt(),
        max_messages=10,
    )

    print("\n👋 Hey there! Welcome to StudyBuddy!")
    print("I'm your friendly AI assistant — ask me anything, from college topics and coding to everyday questions! 🚀")
    print_help()

    while True:
        user_input = input("You: ").strip()
        if not user_input:
            continue
        is_web_command = user_input == "/web" or user_input.startswith("/web ")

        if user_input.lower() in ("quit", "/quit", "exit"):
            print("StudyBuddy: Happy studying! Goodbye.")
            break

        if user_input == "/help":
            print_help()
            continue

        if user_input == "/history":
            show_history(convo)
            continue

        if user_input == "/save" or user_input.startswith("/save "):
            filename = user_input[len("/save"):].strip() or "chat_history.json"
            try:
                convo.save(filename)
                print(f"[Saved conversation to {filename}]\n")
            except OSError as error:
                print(f"[Could not save file: {error}]\n")
            continue

        if user_input == "/load" or user_input.startswith("/load "):
            filename = user_input[len("/load"):].strip() or "chat_history.json"
            try:
                convo.load(filename)
                print(f"[Loaded conversation from {filename}]\n")
            except (FileNotFoundError, ValueError, json.JSONDecodeError, OSError) as error:
                print(f"[Could not load file: {error}]\n")
            continue

        if is_web_command:
            search_query = user_input[len("/web"):].strip()
            if not search_query:
                print("Usage: /web <question>\n")
                continue
            prompt = search_query

        elif user_input == "/explain" or user_input.startswith("/explain "):
            topic = user_input[len("/explain"):].strip()
            if not topic:
                print("Usage: /explain <topic>\n")
                continue
            prompt = explain_concept(topic)

        elif user_input == "/quiz" or user_input.startswith("/quiz "):
            raw = user_input[len("/quiz"):].strip()
            if not raw:
                print("Usage: /quiz <topic> [num_questions]\n")
                continue
            parts = raw.rsplit(" ", 1)
            if len(parts) == 2 and parts[1].isdigit():
                topic, count = parts[0].strip(), max(1, min(int(parts[1]), 10))
            else:
                topic, count = raw, 3
            prompt = quiz_me(topic, num_questions=count)

        elif user_input == "/summarize" or user_input.startswith("/summarize "):
            topic = user_input[len("/summarize"):].strip()
            if not topic:
                print("Usage: /summarize <topic>\n")
                continue
            prompt = summarize_topic(topic)

        else:
            prompt = user_input

        convo.add_message("user", prompt)
        search_query = prompt if is_web_command else (
            user_input if should_search_web(user_input) else None
        )
        search_results = search_web(search_query) if search_query else []
        messages = [message.copy() for message in convo.get_messages()]
        if search_query and search_results:
            messages[-1]["content"] += (
                "\n\n" + format_search_context(search_query, search_results)
            )

        print("StudyBuddy: Thinking...")
        try:
            reply = ask_llm(messages)
            convo.add_message("assistant", reply)
            print(f"\nStudyBuddy:\n{reply}\n")
            sources = [
                (
                    result.get("title") or "Source",
                    urljoin(
                        "https://duckduckgo.com",
                        result.get("href") or result.get("url") or "",
                    ),
                )
                for result in search_results
                if result.get("href") or result.get("url")
            ][:3]
            if sources:
                print("Sources:")
                for title, url in sources:
                    print(f"- {title}: {url}")
                print()
        except (RuntimeError, ValueError) as error:
            convo.pop_last()
            print(f"\n[StudyBuddy error]: {error}\n")


if __name__ == "__main__":
    main()

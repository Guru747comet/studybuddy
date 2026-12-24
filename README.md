# 📚 StudyBuddy — AI Study Assistant & Chatbot

A friendly, ChatGPT-style CLI AI assistant built with Python & Google Gemini 🤖✨

## Week 2 Highlights

- 💬 **Conversation Memory**: Tracks `{role, content}` history so follow-ups stay in context
- 🧩 **Prompt Templates**: Reusable `/explain`, `/quiz`, and `/summarize` modes
- 🛡️ **Safe Context Trimming**: Keeps the last 10 chat messages while pinning the system prompt at index `0`
- 💾 **Save & Load**: Export and resume chats in JSON via `/save` and `/load`
- 🌐 **Live Web Search**: `/web` via `ddgs`

## Setup

1. Install Python 3.9 or later.
2. Install the dependencies:

   ```powershell
   python -m pip install google-genai python-dotenv ddgs
   ```

3. Get a Gemini API key from Google AI Studio.
4. Add the key to the `.env` file:

   ```dotenv
   API_KEY=your_actual_gemini_api_key_here
   ```

   Keep the real key private. The `.env` file is excluded from Git.
5. Start the assistant:

   ```powershell
   python main.py
   ```

Start chatting immediately; StudyBuddy can answer general questions and will
search the web automatically for questions likely to need current facts.

## StudyBuddy Commands

- `/explain <topic>` - Structured beginner-friendly explanation
- `/quiz <topic> [count]` - Practice quiz, defaulting to 3 questions
- `/summarize <topic>` - Five-bullet revision cheat sheet
- `/web <question>` - Search the web and answer a question with source links
- `/history` - View the conversation history and system prompt count
- `/save [filename]` - Save history to JSON
- `/load [filename]` - Load history from JSON
- `/help` - Show available commands
- `quit` - Exit StudyBuddy

StudyBuddy keeps the most recent 10 chat messages and pins the system prompt,
allowing follow-up questions to use conversation context.

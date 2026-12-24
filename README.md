# StudyBuddy - Week 2: Conversational CLI AI Study Assistant

A command-line study assistant built in Python using the Google Gemini API.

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

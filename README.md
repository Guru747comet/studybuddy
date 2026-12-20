# StudyBuddy - Week 1: CLI AI Study Assistant

A command-line study assistant built in Python using the Google Gemini API.

## Setup

1. Install Python 3.9 or later.
2. Install the dependencies:

   ```powershell
   python -m pip install google-genai python-dotenv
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

Enter a subject when prompted, then ask questions in the terminal. Type `quit`
to exit.

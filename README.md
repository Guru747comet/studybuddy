# StudyBuddy: AI Study Assistant & Chatbot 📚🤖

StudyBuddy is a lightweight command-line AI study assistant built in Python using the Google Gemini API. It helps students revise subjects interactively from the terminal with clear, topic-focused explanations.

## ✨ Features
- **Subject-Focused Mode:** Choose a specific subject at startup (such as Python, DBMS, or History) to tailor the assistant's focus.
- **Interactive Terminal Chat:** Ask follow-up study questions in a continuous loop and exit cleanly anytime by typing `quit`.
- **Secure API Key Handling:** Uses `.env` and `python-dotenv` to keep API credentials private and out of source control.
- **Graceful Error Handling:** Catches network or API key issues cleanly without crashing the program.

## 🛠️ Tech Stack
- **Language:** Python 3
- **AI SDK:** `google-genai` (`gemini-3.5-flash-lite`)
- **Configuration:** `python-dotenv`

## 🚀 Setup & Installation

1. **Install the required packages:**
   ```bash
   pip install google-genai python-dotenv
   ```

2. **Create a `.env` file** in the root folder and add your free API key from Google AI Studio:
   ```env
   API_KEY=your_actual_gemini_api_key_here
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

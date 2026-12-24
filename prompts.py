# prompts.py

def build_system_prompt(subject: str = "general studies") -> str:
    """Build StudyBuddy's system prompt for the chosen subject."""
    return (
        f"You are StudyBuddy, a concise study assistant for a college student revising {subject}.\n\n"
        "Guidelines:\n"
        "- Answer the user's question directly, even if it is outside the selected subject.\n"
        f"- Only connect answers back to {subject} when the question is actually related to it.\n"
        "- Be direct and concise. No filler greetings, no emojis, and no unsolicited follow-up pitches.\n"
        "- Use short paragraphs, bullet points, or numbered steps when helpful.\n"
        "- Use the conversation history to answer follow-up questions accurately.\n"
        "- Honesty rule: If you do not know an answer or are unsure, say so clearly instead of guessing."
    )


def explain_concept(topic: str) -> str:
    """Template for structured, beginner-friendly explanations."""
    return (
        f"Explain the topic '{topic}' clearly for a college student.\n"
        "Include:\n"
        "1. A simple one-sentence definition\n"
        "2. How it works (3-5 short bullet points)\n"
        "3. One concrete real-world example or analogy\n"
        "4. One common mistake to avoid"
    )


def quiz_me(topic: str, num_questions: int = 3) -> str:
    """Template for generating practice quiz questions."""
    return (
        f"Create a {num_questions}-question quiz on '{topic}'.\n"
        "Use a mix of short-answer and multiple-choice questions.\n"
        "Do not reveal the answers right away—wait for me to respond first."
    )


def summarize_topic(topic: str) -> str:
    """Template for quick revision notes."""
    return (
        f"Give me a quick revision cheat sheet for '{topic}' in 5 concise bullet points "
        "covering only the key takeaways."
    )

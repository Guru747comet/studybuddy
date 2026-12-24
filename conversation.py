# conversation.py

import json
from pathlib import Path


class Conversation:
    def __init__(self, system_prompt: str, max_messages: int = 10):
        self.system_prompt = system_prompt
        self.max_messages = max_messages
        self.messages: list[dict[str, str]] = [
            {"role": "system", "content": self.system_prompt}
        ]

    def add_message(self, role: str, content: str) -> None:
        """Append a 'user' or 'assistant' message and trim old turns."""
        if role not in ("user", "assistant"):
            raise ValueError(f"Expected role 'user' or 'assistant', got '{role}'")
        self.messages.append({"role": role, "content": content})
        self._trim()

    def _trim(self) -> None:
        """Keep index 0 and at most max_messages recent chat messages."""
        non_system = self.messages[1:]
        if len(non_system) > self.max_messages:
            non_system = non_system[-self.max_messages:]
            while non_system and non_system[0]["role"] == "assistant":
                non_system.pop(0)
            self.messages = [self.messages[0]] + non_system

    def get_messages(self) -> list[dict[str, str]]:
        """Return a copy of the message history."""
        return self.messages.copy()

    def pop_last(self) -> None:
        """Remove the last message if an API call fails."""
        if len(self.messages) > 1:
            self.messages.pop()

    def save(self, filepath: str = "chat_history.json") -> None:
        Path(filepath).write_text(
            json.dumps(self.messages, indent=2, ensure_ascii=False),
            encoding="utf-8",
        )

    def load(self, filepath: str = "chat_history.json") -> None:
        path = Path(filepath)
        if not path.exists():
            raise FileNotFoundError(f"No saved conversation found at '{filepath}'")

        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, list) or not all(
            isinstance(m, dict)
            and m.get("role") in ("system", "user", "assistant")
            and isinstance(m.get("content"), str)
            for m in data
        ):
            raise ValueError("Invalid conversation history format.")

        non_system = [m for m in data if m["role"] != "system"]
        self.messages = [{"role": "system", "content": self.system_prompt}] + non_system
        self._trim()

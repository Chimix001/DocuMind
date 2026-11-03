
from typing import Dict, List
from threading import Lock


class ConversationMemory:
    def __init__(self, max_messages: int = 10):
        """
        Manage conversation history for multiple chat sessions.

        max_messages: Maximum number of messages (user + assistant)
                      to retain per conversation.
        """
        self.max_messages = max_messages
        self.conversations: Dict[str, List[dict]] = {}
        self.lock = Lock()

    def create_conversation(self, conversation_id: str):
        """Create a new conversation if it doesn't exist."""
        with self.lock:
            if conversation_id not in self.conversations:
                self.conversations[conversation_id] = []

        return conversation_id

    def add_message(self, conversation_id: str, role: str, content: str):
        """Add a user or assistant message to conversation history."""

        if role not in ("user", "assistant"):
            raise ValueError("Role must be 'user' or 'assistant'.")

        if not content.strip():
            raise ValueError("Message content cannot be empty.")

        with self.lock:
            if conversation_id not in self.conversations:
                self.conversations[conversation_id] = []

            self.conversations[conversation_id].append({
                "role": role,
                "content": content
            })

            # Keep only the most recent messages.
            self.conversations[conversation_id] = (
                self.conversations[conversation_id][-self.max_messages:]
            )

    def get_history(self, conversation_id: str) -> List[dict]:
        """Retrieve the conversation history."""
        with self.lock:
            return self.conversations.get(conversation_id, []).copy()

    def clear_conversation(self, conversation_id: str):
        """Clear a specific conversation."""
        with self.lock:
            self.conversations.pop(conversation_id, None)

    def clear_all(self):
        """Clear all conversation histories."""
        with self.lock:
            self.conversations.clear()


# Shared memory instance for the application.
conversation_memory = ConversationMemory(max_messages=10)


from app.memory.conversation import conversation_memory

# Create a conversation
conversation_id = "chat_001"
conversation_memory.create_conversation(conversation_id)

# Add messages
conversation_memory.add_message(
    conversation_id,
    "user",
    "What ingredients are required for making soap?"
)

conversation_memory.add_message(
    conversation_id,
    "assistant",
    "The ingredients include oils, caustic soda and water."
)

conversation_memory.add_message(
    conversation_id,
    "user",
    "What are their functions?"
)

# Retrieve conversation history
history = conversation_memory.get_history(conversation_id)

for message in history:
    print(f"{message['role']}: {message['content']}")

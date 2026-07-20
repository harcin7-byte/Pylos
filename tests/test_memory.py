from memory.conversation import ConversationMemory

memory = ConversationMemory()
memory.add_user("Hello")
memory.add_assistant("Hi!")
print(memory.get_messages())
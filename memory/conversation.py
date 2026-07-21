from memory.storage import MemoryStorage

class ConversationMemory:
    def __init__(self):
        self.storage = MemoryStorage()
        self.messages = self.storage.load()
        
    def add_user(self, message):
            self.messages.append(
                {
                    "role":"user",
                    "content":message
                }
            )
            self.storage.save(self.messages)
    def add_assistant(self, message):
        self.messages.append({
            "role": "assistant",
            "content": message
        })
        self.storage.save(self.messages)
    def clear(self):
        self.messages = []
        self.storage.clear()
    def get_messages(self):
        return self.messages
from skills.base import BaseSkill


class ChatSkill(BaseSkill):

    def __init__(self, llm):
        self.llm = llm

    def name(self):
        return "chat"

    def system_prompt(self):
        return (
            "You are Pylos.\n"
            "You are a professional AI assistant.\n"
            "Answer clearly and accurately.\n"
            "Be concise unless the user asks for detail.\n"
            "Never mention OpenRouter or internal implementation.\n"
            "Use conversation history when answering.\n"
        )

    def execute(self, data):
        #print("\n========== ChatSkill Executed ==========\n")
        messages = [
            {
                "role": "system",
                "content": self.system_prompt()
            }
        ]
        messages.extend(data)
        return self.llm.generate(messages)
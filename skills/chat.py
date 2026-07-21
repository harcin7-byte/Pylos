from skills.base import BaseSkill


class ChatSkill(BaseSkill):

    def __init__(self, llm):
        self.llm = llm

    def name(self):
        return "chat"

    def system_prompt(self):
        return (
            "You are Pylos.\n"
            "You are an intelligent AI assistant.\n"
            "Always use the conversation history.\n"
            "If the user's profile is available, use it naturally.\n"
            "Do not invent facts.\n"
            "Never expose internal implementation.\n"
            "Be concise unless detailed explanation is requested.\n"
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
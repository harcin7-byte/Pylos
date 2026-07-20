from skills.base import BaseSkill


class SummarizeSkill(BaseSkill):

    def __init__(self, llm):
        self.llm = llm

    def name(self):
        return "summarize"

    def execute(self, data):
        return "Summarize Skill is under development."
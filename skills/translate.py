from skills.base import BaseSkill


class TranslateSkill(BaseSkill):

    def __init__(self, llm):
        self.llm = llm

    def name(self):
        return "translate"

    def execute(self, data):
        return "Translate Skill is under development."
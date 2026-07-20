"""Registers every available skill."""

from core.registry import SkillRegistry
from skills.calculator import CalculatorSkill
from skills.chat import ChatSkill
from skills.search import SearchSkill
from skills.translate import TranslateSkill
from skills.summarize import SummarizeSkill

class SkillManager:
    def __init__(self, llm):

        self.registry = SkillRegistry()
        self.registry.register(
            CalculatorSkill()
        )
        self.registry.register(
            ChatSkill(llm)
        )
        self.registry.register(
            SearchSkill()
        )
        self.registry.register(
            TranslateSkill(llm)
        )

        self.registry.register(
            SummarizeSkill(llm)
        )

    def get_registry(self):
        return self.registry
"""
Pylos Planner

The planner decides which action should be taken
based on the parsed command.
"""

from dataclasses import dataclass
from core.parser import ParsedCommand


@dataclass
class Plan:
    action: str
    use_llm: bool
    confidence: float


class Planner:

    def create_plan(self, command: ParsedCommand) -> Plan:

        intent = command.intent

        # -------------------------
        # Calculator
        # -------------------------
        if intent == "calculate":
            return Plan(
                action="calculator",
                use_llm=False,
                confidence=1.0
            )

        # -------------------------
        # Search
        # -------------------------
        elif intent == "search":
            return Plan(
                action="search",
                use_llm=False,
                confidence=0.95
            )

        # -------------------------
        # Translate
        # -------------------------
        elif intent == "translate":
            return Plan(
                action="translate",
                use_llm=True,
                confidence=0.95
            )

        # -------------------------
        # Summarize
        # -------------------------
        elif intent == "summarize":
            return Plan(
                action="summarize",
                use_llm=True,
                confidence=0.95
            )

        # -------------------------
        # Question
        # -------------------------
        elif intent == "question":
            return Plan(
                action="chat",
                use_llm=True,
                confidence=0.90
            )

        # -------------------------
        # Default Chat
        # -------------------------
        return Plan(
            action="chat",
            use_llm=True,
            confidence=0.80
        )
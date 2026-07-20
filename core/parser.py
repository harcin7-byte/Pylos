"""Pylos Parser
The parser is responsible for understanding the user's input
and converting it into a structured command that the Planner
can understand.
"""

from dataclasses import dataclass
import re

@dataclass
class ParsedCommand:
    """Represents the parsed result of a user's input."""
    intent: str
    entities: dict
    raw_text: str
    confidence: float

class Parser:
    """Rule-based parser (Version 1)

    Later this can be upgraded to an AI-powered parser,
    but the interface will remain the same."""

    def parse(self, text: str) -> ParsedCommand:
        text = text.strip()
        lower = text.lower()

        # -------------------------
        # Calculator
        # -------------------------
        if re.fullmatch(r"[0-9+\-*/(). ]+", text):
            return ParsedCommand(
                intent="calculate",
                entities={},
                raw_text=text,
                confidence=0.99
            )

        # -------------------------
        # Translation
        # -------------------------
        if "translate" in lower:
            return ParsedCommand(
                intent="translate",
                entities={},
                raw_text=text,
                confidence=0.95
            )

        # -------------------------
        # Summarization
        # -------------------------
        if "summarize" in lower:
            return ParsedCommand(
                intent="summarize",
                entities={},
                raw_text=text,
                confidence=0.95
            )

        # -------------------------
        # Search
        # -------------------------
        if lower.startswith("search"):
            return ParsedCommand(
                intent="search",
                entities={},
                raw_text=text,
                confidence=0.95
            )

        # -------------------------
        # Question
        # -------------------------
        if text.endswith("?"):
            return ParsedCommand(
                intent="question",
                entities={},
                raw_text=text,
                confidence=0.90
            )

        # -------------------------
        # Default Chat
        # -------------------------
        return ParsedCommand(
            intent="chat",
            entities={},
            raw_text=text,
            confidence=0.80
        )
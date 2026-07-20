"""
Pylos Memory Extractor
Extracts structured user information from natural language.
Version 1.0 (Rule-Based)
Later this entire class can be replaced by an LLM-based extractor
without changing the rest of the project.
"""

import re

class MemoryExtractor:
    def extract(self, text: str) -> dict:
        text = text.strip()
        facts = {}

        # -------------------------------------------------
        # Name
        # -------------------------------------------------

        patterns = [
            r"\bmy name is\s+([A-Za-z]+)",
            r"\bi am\s+([A-Za-z]+)",
            #r"\bi'm\s+([A-Za-z]+)",
            r"\bcall me\s+([A-Za-z]+)",
            r"\byou can call me\s+([A-Za-z]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                facts["name"] = match.group(1).title()
                break

        # -------------------------------------------------
        # Location
        # -------------------------------------------------

        patterns = [
            r"\bi live in\s+([A-Za-z ]+)",
            r"\bi am from\s+([A-Za-z ]+)",
            r"\bi'm from\s+([A-Za-z ]+)",
            r"\bliving in\s+([A-Za-z ]+)",
            r"\bbased in\s+([A-Za-z ]+)",
            r"\bcurrently in\s+([A-Za-z ]+)",
            r"\bI'm currently staying in\s+([A-Za-z ]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                facts["location"] = match.group(1).strip().title()
                break

        # -------------------------------------------------
        # Language
        # -------------------------------------------------

        patterns = [
            r"\bi speak\s+([A-Za-z, ]+)",
            r"\bi know\s+([A-Za-z, ]+)",
            r"\bmy language is\s+([A-Za-z, ]+)",
            r"\bmy languages are\s+([A-Za-z, ]+)",
        ]

        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                languages = [
                    x.strip().title()
                    for x in match.group(1).split(",")
                    if x.strip()
                ]
                facts["language"] = languages
                break

        # -------------------------------------------------
        # Email
        # -------------------------------------------------

        match = re.search(
            r"([a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+)",
            text
        )
        if match:
            facts["email"] = match.group(1)
        # -------------------------------------------------
        # Phone Number
        # -------------------------------------------------

        match = re.search(
            r"(\+?\d[\d\s\-]{8,15})",
            text
        )

        if match:
            facts["phone"] = match.group(1).strip()

        # -------------------------------------------------
        # Profession
        # -------------------------------------------------

        patterns = [
            r"\bi am a[n]?\s+([A-Za-z ]+)",
            r"\bi work as a[n]?\s+([A-Za-z ]+)",
            r"\bi work as\s+([A-Za-z ]+)",
            r"\bmy profession is\s+([A-Za-z ]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                facts["profession"] = match.group(1).strip().title()
                break

        # -------------------------------------------------
        # Company
        # -------------------------------------------------
        patterns = [
            r"\bi work at\s+([A-Za-z0-9 ]+)",
            r"\bi am employed at\s+([A-Za-z0-9 ]+)",
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                facts["company"] = match.group(1).strip()
                break
        return facts
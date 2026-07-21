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
            r"\bi live in\s+([A-Za-z ]+?)(?=\.|,|$|\sis\b|\swas\b|\sand\b)",
            r"\bi am from\s+([A-Za-z ]+?)(?=\.|,|$|\sis\b|\swas\b|\sand\b)",
            r"\bi'm from\s+([A-Za-z ]+?)(?=\.|,|$|\sis\b|\swas\b|\sand\b)",
            r"\bliving in\s+([A-Za-z ]+?)(?=\.|,|$|\sis\b|\swas\b|\sand\b)",
            r"\bbased in\s+([A-Za-z ]+?)(?=\.|,|$)",
            r"\bcurrently in\s+([A-Za-z ]+?)(?=\.|,|$)",
            r"\bcurrently staying in\s+([A-Za-z ]+?)(?=\.|,|$)",
        ]

        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                facts["location"] = match.group(1).strip().title()
                break

        # -------------------------------------------------
        # Language
        # -------------------------------------------------

        known_languages = [
            "english",
            "hindi",
            "german",
            "japanese",
            "spanish",
            "french",
            "korean",
            "chinese",
            "arabic",
            "russian",
        ]

        found = []

        for language in known_languages:
            if re.search(rf"\b{language}\b", text, re.IGNORECASE):
                found.append(language.title())

        if found:
            facts["language"] = found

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
                r"\bi am an?\s+([A-Za-z ]+)",
                r"\bi'm an?\s+([A-Za-z ]+)",
                r"\bi work as an?\s+([A-Za-z ]+)",
                r"\bi work as\s+([A-Za-z ]+)",
                r"\bmy profession is\s+([A-Za-z ]+)",
                r"\bi'm the\s+([A-Za-z ]+)",
                r"\bi am the\s+([A-Za-z ]+)",
                 r"\bi work at\s+([A-Za-z0-9 &.-]+)",
                r"\bi am employed at\s+([A-Za-z0-9 &.-]+)",
                r"\bi founded\s+([A-Za-z0-9 &.-]+)",
                r"\bi'm the founder of\s+([A-Za-z0-9 &.-]+)",
                r"\bi am the founder of\s+([A-Za-z0-9 &.-]+)",
                r"\bi own\s+([A-Za-z0-9 &.-]+)",
                r"\bi run\s+([A-Za-z0-9 &.-]+)",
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
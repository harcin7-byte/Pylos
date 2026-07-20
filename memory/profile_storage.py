import json
from pathlib import Path

class ProfileStorage:
    def __init__(self):
        self.file = Path("profile.json")

    def load(self):
        if not self.file.exists():
            return {}
        with open(self.file, "r", encoding="utf8") as f:
            return json.load(f)

    def save(self, profile):
        with open(self.file, "w", encoding="utf8") as f:
            json.dump(profile, f, indent=4)
import json
from json import JSONDecodeError
from pathlib import Path


class MemoryStorage:

    def __init__(self, filename="memory.json"):
        self.file = Path(filename)

    def exists(self):
        return self.file.exists()

    def load(self):
        if not self.exists():
            return []

        try:
            with open(self.file, "r", encoding="utf-8") as f:
                data = json.load(f)

                if isinstance(data, list):
                    return data

                return []

        except (JSONDecodeError, OSError):
            return []

    def save(self, data):
        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)

    def clear(self):
        self.save([])
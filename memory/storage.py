import json
from pathlib import Path


class MemoryStorage:
    def __init__(self, filename="memory.json"):
        self.file = Path(filename)
    def exists(self):
        return self.file.exists()
    def load(self):
        if not self.exists():
            return []
        with open(self.file, "r", encoding="utf-8") as f:
            return json.load(f)
    def save(self, data):
        with open(self.file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
    def clear(self):
        self.save([])
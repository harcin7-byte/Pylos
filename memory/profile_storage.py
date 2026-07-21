#from memory.profile_storage import ProfileStorage
import json
from pathlib import Path

class UserProfile:

    def __init__(self):
        self.storage = ProfileStorage()
        default_profile = {
            "name": None,
            "location": None,
            "language": [],
            "email": None,
            "phone": None,
            "profession": None,
            "company": None
        }
        loaded = self.storage.load()
        # Upgrade old profiles automatically
        for key, value in default_profile.items():
            loaded.setdefault(key, value)
        self.data = loaded
        # Save upgraded profile
        self.storage.save(self.data)

    def set(self, key, value):
        if key not in self.data:
            return
        # Merge languages instead of overwriting
        if key == "language":
            current = set(self.data["language"])
            if isinstance(value, list):
                current.update(value)
            else:
                current.add(value)
            self.data["language"] = sorted(current)
        else:
            self.data[key] = value
            self.storage.save(self.data)

    def get(self, key):
        return self.data.get(key)

    def all(self):
        return self.data.copy()
    
class ProfileStorage:

    def __init__(self):
        self.file = Path("profile.json")
    def load(self):
        if not self.file.exists():
            return {}
        try:
            with open(self.file, "r", encoding="utf8") as f:
                return json.load(f)
        except json.JSONDecodeError:
            return {}
    def save(self, profile):
        with open(self.file, "w", encoding="utf8") as f:
            json.dump(
                profile,
                f,
                indent=4,
                ensure_ascii=False
            )
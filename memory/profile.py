"""
Pylos User Profile

Stores long-term user information.

This class is responsible for:
- Loading profile.json
- Saving profile.json
- Updating user facts
- Providing profile information to the LLM
"""

from memory.profile_storage import ProfileStorage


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
            "company": None,
        }

        loaded = self.storage.load()

        # Handle empty or corrupted profile
        if not isinstance(loaded, dict):
            loaded = {}

        # Add missing keys automatically
        for key, value in default_profile.items():
            loaded.setdefault(key, value)

        # Ensure language is always a list
        if not isinstance(loaded["language"], list):
            loaded["language"] = []

        self.data = loaded

        # Save repaired profile
        self.storage.save(self.data)

    # --------------------------------------------------
    # Update a profile field
    # --------------------------------------------------

    def set(self, key, value):

        if key not in self.data:
            return

        # Ignore empty values
        if value is None:
            return

        # -------------------------
        # Language
        # -------------------------

        if key == "language":

            current = self.data.get("language", [])

            if not isinstance(current, list):
                current = []

            if isinstance(value, list):
                current.extend(value)
            else:
                current.append(value)

            # Remove duplicates while preserving order
            unique = []

            for item in current:

                item = item.strip().title()

                if item and item not in unique:
                    unique.append(item)

            self.data["language"] = unique

        # -------------------------
        # Everything else
        # -------------------------

        else:

            self.data[key] = value

        self.storage.save(self.data)

    # --------------------------------------------------

    def get(self, key):
        return self.data.get(key)

    # --------------------------------------------------

    def all(self):
        return self.data.copy()

    # --------------------------------------------------

    def clear(self):
        """
        Reset the profile.
        """

        self.data = {
            "name": None,
            "location": None,
            "language": [],
            "email": None,
            "phone": None,
            "profession": None,
            "company": None,
        }

        self.storage.save(self.data)

    def forget(self, key):

        if key not in self.data:
            return False
        if key == "language":
            self.data[key] = []
        else:
            self.data[key] = None
        self.storage.save(self.data)
        return True
    
    def forget_language(self, language):
        current = self.data.get("language", [])
        if language.title() in current:
            current.remove(language.title())
        self.storage.save(self.data)

    # --------------------------------------------------

    def system_prompt(self):

        profile = self.data

        languages = profile.get("language")

        if not isinstance(languages, list):
            languages = []

        return {
            "role": "system",
            "content": f"""
Known User Profile

Name: {profile.get("name") or "Unknown"}
Location: {profile.get("location") or "Unknown"}
Languages: {", ".join(languages) if languages else "Unknown"}
Email: {profile.get("email") or "Unknown"}
Phone: {profile.get("phone") or "Unknown"}
Profession: {profile.get("profession") or "Unknown"}
Company: {profile.get("company") or "Unknown"}

Instructions:
- Use this information only when it is relevant.
- Never invent user profile information.
- If the user corrects any field, always prefer the latest information.
"""
        }
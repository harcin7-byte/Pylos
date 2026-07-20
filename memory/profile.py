from memory.profile_storage import ProfileStorage
class UserProfile:
    def __init__(self):
        self.storage = ProfileStorage()
        loaded = self.storage.load()
        self.data = loaded if loaded else{
            "name": None,
            "location": None,
            "language": [],
            "email": None,
            "phone": None,
            "profession": None,
            "company": None
        }
    def set(self, key, value):
        self.data[key] = value
        self.storage.save(self.data)

    def get(self, key):
        return self.data.get(key)

    def all(self):
        return self.data
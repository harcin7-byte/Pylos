"""
Pylos Registry
Keeps track of all available skills.

Skill Registry
"""

class SkillRegistry:

    def __init__(self):
        self.skills = {}

    def register(self, skill):
        self.skills[skill.name()] = skill

    def get(self, name):
        return self.skills.get(name)

    def exists(self, name):
        return name in self.skills

    def list_skills(self):
        return list(self.skills.keys())
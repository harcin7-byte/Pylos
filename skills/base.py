"""
Base class for every Pylos Skill.
"""

from abc import ABC, abstractmethod

class BaseSkill(ABC):

    @abstractmethod
    def execute(self, data):
        pass

    @abstractmethod
    def name(self):
        pass
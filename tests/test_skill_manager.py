from core.skill_manager import SkillManager
from llm.provider_factory import ProviderFactory

llm = ProviderFactory.create()

manager = SkillManager(llm)

registry = manager.get_registry()

print()

print("Registered Skills")

print("-----------------")

for skill in registry.list_skills():

    print(skill)
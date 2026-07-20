from core.registry import SkillRegistry
from skills.calculator import CalculatorSkill

registry = SkillRegistry()

registry.register(
    CalculatorSkill()
)

print()

print("Registered Skills")

print("----------------")

print(registry.list_skills())

print()

calculator = registry.get("calculator")

print(

    calculator.execute("10*5+7")

)

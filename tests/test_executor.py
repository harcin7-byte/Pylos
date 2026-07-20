from core.executor import Executor
from core.skill_manager import SkillManager
from llm.provider_factory import ProviderFactory
from core.planner import Plan

llm = ProviderFactory.create()

manager = SkillManager(llm)

executor = Executor(manager.get_registry())

plan = Plan(
    action="calculator",
    use_llm=False,
    confidence=1.0
)

result = executor.execute(plan, "2+5*6")

print(result)
from core.router import Router
from core.parser import Parser
from core.planner import Planner
from core.executor import Executor
from core.skill_manager import SkillManager
from llm.provider_factory import ProviderFactory

# Create LLM
llm = ProviderFactory.create()

# Create Skill Manager
manager = SkillManager(llm)

# Get Registry
registry = manager.get_registry()

# Create Executor
executor = Executor(registry)

# Create Planner
planner = Planner()

# Create Router
router = Router(planner, executor)

# Create Parser
parser = Parser()

# Parse input
command = parser.parse("2+5*6")

# Route request
result = router.route(command, "2+5*6")

print(result)
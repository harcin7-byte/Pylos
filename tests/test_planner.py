from core.parser import Parser
from core.planner import Planner

parser = Parser()
planner = Planner()

tests = [
    "Hello",
    "What is Python?",
    "Translate hello to Hindi",
    "Summarize this article",
    "Search FastAPI",
    "2+5*6-1"
]

for text in tests:

    command = parser.parse(text)
    plan = planner.create_plan(command)

    print("-" * 50)
    print(f"Input      : {text}")
    print(f"Intent     : {command.intent}")
    print(f"Action     : {plan.action}")
    print(f"Use LLM    : {plan.use_llm}")
    print(f"Confidence : {plan.confidence}")
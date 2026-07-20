from core.parser import Parser
from core.planner import Planner
from core.router import Router
from core.executor import Executor
from core.registry import SkillRegistry
from skills.chat import ChatSkill
from skills.calculator import CalculatorSkill
from config import settings
from core.logger import logger
from llm.provider_factory import ProviderFactory
from memory.conversation import ConversationMemory
from memory.profile import UserProfile
from memory.extractor import MemoryExtractor


class PylosApp:
    def __init__(self):
        self.settings = settings
        self.logger = logger
        self.llm = ProviderFactory.create()
        self.memory = ConversationMemory()
        self.parser = Parser()
        self.planner = Planner()
        self.profile = UserProfile()
        self.extractor = MemoryExtractor()
        self.registry = SkillRegistry()
        self.registry.register(ChatSkill(self.llm))
        self.registry.register(CalculatorSkill())
        self.executor = Executor(self.registry)
        self.router = Router(
            self.planner,
            self.executor
        )
        

        self.logger.info("Initializing Pylos")
        self.logger.info(f"LLM Provider: {self.llm.provider_name()}")
        
    def run(self):
        self.logger.info("Application Started")
        while True:
            question = input("\nYou: ").strip()
            facts = self.extractor.extract(question)
            for key, value in facts.items():
                self.profile.set(key, value)
            if question.lower() in ["exit", "quit"]:
                break
            # -------------------------
            # Store user message
            # -------------------------
            self.memory.add_user(question)

            # -------------------------
            # Parse user input
            # -------------------------
            command = self.parser.parse(question)
            messages = self.memory.get_messages()
            response = self.router.route(
                command,
                messages)

            # -------------------------
            # Decide what data the skill needs
            # -------------------------
            if command.intent == "calculate":
                data = command.raw_text
            else:
                data = self.memory.get_messages()

            # -------------------------
            # Execute through the pipeline
            # -------------------------
            #response = self.router.route(command, data)

            # -------------------------
            # Save assistant reply
            # -------------------------
            if command.intent != "calculate":
                self.memory.add_assistant(response)

            # -------------------------
            # Display response
            # -------------------------
            print(f"\nPylos: {response}")
            print(self.profile.all())
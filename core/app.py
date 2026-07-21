"""
Pylos Application
Coordinates the complete pipeline:
User
  ↓
Memory Extraction
  ↓
Conversation Memory
  ↓
Parser
  ↓
Planner
  ↓
Router
  ↓
Executor
  ↓
Skill
  ↓
LLM / Calculator
"""

import time
from config import settings
from core.logger import (
    logger,
    log_user,
    log_intent,
    log_action,
    log_response,
)

from core.parser import Parser
from core.planner import Planner
from core.router import Router
from core.executor import Executor
from core.registry import SkillRegistry
from llm.provider_factory import ProviderFactory
from memory.conversation import ConversationMemory
from memory.profile import UserProfile
from memory.extractor import MemoryExtractor
from skills.chat import ChatSkill
from skills.calculator import CalculatorSkill

class PylosApp:
    def __init__(self):
        self.settings = settings
        self.logger = logger

        # -------------------------
        # LLM
        # -------------------------

        self.llm = ProviderFactory.create()

        # -------------------------
        # Memory
        # -------------------------

        self.memory = ConversationMemory()
        self.profile = UserProfile()
        self.extractor = MemoryExtractor()

        # -------------------------
        # Core Components
        # -------------------------

        self.parser = Parser()
        self.planner = Planner()

        # -------------------------
        # Skills
        # -------------------------

        self.registry = SkillRegistry()
        self.registry.register(
            ChatSkill(self.llm)
        )
        self.registry.register(
            CalculatorSkill()
        )

        # -------------------------
        # Executor
        # -------------------------

        self.executor = Executor(
            self.registry
        )

        # -------------------------
        # Router
        # -------------------------

        self.router = Router(
            self.planner,
            self.executor
        )

        # -------------------------
        # Startup Logs
        # -------------------------

        self.logger.info("Initializing Pylos")
        self.logger.info(
            f"LLM Provider: {self.llm.provider_name()}"
        )

    # =========================================================

    def run(self):
        self.logger.info("Application Started")
        while True:
            question = input("\nYou: ").strip()

            # ------------------------------------
            # Exit
            # ------------------------------------

            if question.lower() in ("exit", "quit"):
                print("\nGoodbye!\n")
                break
            start = time.perf_counter()

            # ------------------------------------
            # Logging
            # ------------------------------------

            log_user(question)

            # ------------------------------------
            # Extract Profile Information
            # ------------------------------------

            facts = self.extractor.extract(question)
            for key, value in facts.items():
                if value is not None:
                    self.profile.set(
                        key,
                        value
                    )

            # ------------------------------------
            # Save User Message
            # ------------------------------------

            self.memory.add_user(question)

            # ------------------------------------
            # Parse
            # ------------------------------------

            command = self.parser.parse(question)
            log_intent(command.intent)

            # ------------------------------------
            # Planning
            # ------------------------------------

            plan = self.planner.create_plan(command)
            log_action(plan.action)

            # ------------------------------------
            # Build Skill Input
            # ------------------------------------

            if command.intent == "calculate":
                data = command.raw_text
            else:
                profile_context = self.profile.system_prompt()
                messages = self.memory.get_messages()
                data = [
                    profile_context,
                    *messages
                ]

            # ------------------------------------
            # Execute
            # ------------------------------------

            response = self.router.route(
                command,
                data
            )

            # ------------------------------------
            # Save Assistant Response
            # ------------------------------------

            if command.intent != "calculate":
                self.memory.add_assistant(response)

            # ------------------------------------
            # Logging
            # ------------------------------------

            log_response(response)
            elapsed = time.perf_counter() - start

            # ------------------------------------
            # Output
            # ------------------------------------

            print(
                f"\nPylos ({elapsed:.2f}s): {response}"
            )

            # ------------------------------------
            # Debug (remove before release)
            # ------------------------------------

            if self.settings.DEBUG:
                print("\n========== PROFILE ==========")
                print(self.profile.all())
                print("=============================\n")
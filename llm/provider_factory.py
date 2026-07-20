from config import settings
from llm.providers.openrouter import OpenRouterLLM

class ProviderFactory:
    @staticmethod
    def create():
        provider = settings.AI_PROVIDER
        if not provider:
            raise ValueError("AI_PROVIDER is missing in .env")
        if provider.lower() == "openrouter":
            return OpenRouterLLM()
        raise ValueError(f"Unsupported provider: {provider}")

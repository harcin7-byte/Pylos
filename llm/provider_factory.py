from config import settings
from llm.providers.openrouter import OpenRouterLLM
from core.exceptions import ProviderError

class ProviderFactory:
    @staticmethod
    def create():
        provider = settings.AI_PROVIDER
        if not provider:
            raise ProviderError("AI_PROVIDER is missing in .env")
        if provider.lower() == "openrouter":
            return OpenRouterLLM()
        raise ProviderError(f"Unsupported provider: {provider}")

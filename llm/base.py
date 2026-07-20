"""
Base interface for all LLM providers.
Every provider (OpenRouter, OpenAI, Gemini, Perplexity)
must implement the methods defined here."""

from abc import ABC, abstractmethod

class BaseLLM(ABC):

    @abstractmethod
    def generate(self, messages: list):
        pass
    
    @abstractmethod
    def provider_name(self) -> str:
        """Return provider name."""
        pass
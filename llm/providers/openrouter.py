"""
OpenRouter Provider
Compatible with GPT-5, Claude, Gemini and other OpenRouter models.
"""

from llm.base import BaseLLM
from llm.client import LLMClient
from config import settings
from core.exceptions import ProviderError


class OpenRouterLLM(BaseLLM):

    def __init__(self):
        self.api_key = settings.OPENROUTER_API_KEY
        self.base_url = settings.OPENROUTER_BASE_URL.rstrip("/")
        self.model = settings.MODEL
        self.client = LLMClient()

    def provider_name(self) -> str:
        return "OpenRouter"

    def generate(self, messages: list) -> str:

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": self.model,
            "messages": messages,

            # Increase this if needed
            "max_tokens": 1200,

            # GPT-5 works fine without explicit reasoning.
            # Uncomment only if you actually need reasoning.
            #
            # "reasoning": {
            #     "effort": "low"
            # }
        }

        try:

            response = self.client.post(
                url=f"{self.base_url}/chat/completions",
                headers=headers,
                payload=payload,
            )

        except Exception as e:
            raise ProviderError(
                f"Unable to connect to OpenRouter.\n{e}"
            )

        if response.status_code != 200:
            raise ProviderError(
                f"""
OpenRouter returned an error.

Status Code:
{response.status_code}

Response:
{response.text}
"""
            )

        data = response.json()

        if "choices" not in data or not data["choices"]:
            raise ProviderError(
                f"Invalid response from OpenRouter.\n\n{data}"
            )

        choice = data["choices"][0]

        finish_reason = choice.get("finish_reason")

        message = choice.get("message", {})

        content = message.get("content")

        # ---------------------------------------------------
        # Normal successful response
        # ---------------------------------------------------

        if isinstance(content, str) and content.strip():
            return content.strip()

        # ---------------------------------------------------
        # Model stopped because of token limit
        # ---------------------------------------------------

        if finish_reason == "length":

            reasoning = message.get("reasoning")

            if reasoning:
                return (
                    "The model used all available output tokens while reasoning.\n"
                    "Increase max_tokens or reduce conversation history."
                )

            return (
                "The response exceeded the maximum token limit.\n"
                "Increase max_tokens."
            )

        # ---------------------------------------------------
        # Content Filter
        # ---------------------------------------------------

        if finish_reason == "content_filter":
            return (
                "The model could not answer because the response "
                "was filtered."
            )

        # ---------------------------------------------------
        # Tool call without text
        # ---------------------------------------------------

        if message.get("tool_calls"):
            return (
                "The model attempted to call a tool, "
                "but tool execution is not implemented yet."
            )

        # ---------------------------------------------------
        # Unknown case
        # ---------------------------------------------------

        raise ProviderError(
            f"""
OpenRouter returned no assistant message.

Finish Reason:
{finish_reason}

Raw Response:

{data}
"""
        )
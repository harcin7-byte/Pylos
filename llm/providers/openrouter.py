from llm.base import BaseLLM
import requests
from config import settings
from llm.client import LLMClient

class OpenRouterLLM(BaseLLM):
  def generate(self,messages: list) -> str:
    headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
    payload = {
        "model": self.model,
        "messages": messages,
        "max_tokens": 500,
        "reasoning": {
        "effort": "low"
            }
        
        }
    response = self.client.post(
            url=f"{self.base_url}/chat/completions",
            headers=headers,
            payload=payload
        )
    if response.status_code != 200:
        raise Exception(
        f"OpenRouter Error {response.status_code}: {response.text}"
    )
    data = response.json()
    message = data["choices"][0]["message"]
    content = message.get("content")
    if content is None:
        raise Exception(
            f"Model returned no content.\n"
            f"Finish reason: {data['choices'][0]['finish_reason']}\n"
            f"Full response: {data}"
        )
    return content
  
  def provider_name(self) -> str:
        return "OpenRouter"    
  def __init__(self):
        self.api_key = settings.OPENROUTER_API_KEY
        self.base_url = settings.OPENROUTER_BASE_URL
        self.model = settings.MODEL
        self.client = LLMClient()
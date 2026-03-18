from app.core.config import Settings
from app.integrations.ai.base import AIClient


class OpenAIClient(AIClient):
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.client = None
        try:
            from openai import AsyncOpenAI

            self.client = AsyncOpenAI(api_key=settings.openai_api_key)
        except ImportError:
            self.client = None

    async def generate(self, prompt: str) -> str:
        if not self.settings.openai_api_key:
            return "Missing OPENAI_API_KEY. Update your environment to enable model calls."

        if self.client is None:
            return "OpenAI SDK is not installed. Add 'openai' to dependencies."

        response = await self.client.chat.completions.create(
            model=self.settings.ai_model,
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2,
        )

        message = response.choices[0].message.content if response.choices else None
        return message or "Model returned an empty response."

from app.core.config import Settings
from app.integrations.ai.base import AIClient
from app.integrations.ai.openai_client import OpenAIClient


class PlaceholderAIClient(AIClient):
    def __init__(self, provider: str) -> None:
        self.provider = provider

    async def generate(self, prompt: str) -> str:
        return (
            f"AI provider '{self.provider}' is not implemented yet. "
            "Add an adapter under app/integrations/ai and register it in factory.py."
        )


def build_ai_client(settings: Settings) -> AIClient:
    provider = settings.ai_provider.lower()

    if provider == "openai":
        return OpenAIClient(settings)

    return PlaceholderAIClient(settings.ai_provider)

from app.core.config import get_settings
from app.domains.chat.schemas import ChatRequest, ChatResponse
from app.integrations.ai.factory import build_ai_client


class ChatService:
    def __init__(self) -> None:
        self.settings = get_settings()
        self.client = build_ai_client(self.settings)

    async def generate_response(self, payload: ChatRequest) -> ChatResponse:
        text = await self.client.generate(payload.message)
        return ChatResponse(
            response=text,
            provider=self.settings.ai_provider,
            model=self.settings.ai_model,
        )

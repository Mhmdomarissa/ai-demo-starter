from fastapi import APIRouter

from app.domains.chat.schemas import ChatRequest, ChatResponse
from app.domains.chat.service import ChatService

router = APIRouter()
service = ChatService()


@router.post("", response_model=ChatResponse)
async def chat(payload: ChatRequest) -> ChatResponse:
    return await service.generate_response(payload)

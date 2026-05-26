from fastapi import APIRouter

from app.models.chat_model import ChatRequest
from app.services.chat_service import generate_reply

router = APIRouter()

@router.post("/api/chat")
async def chat(request: ChatRequest):

    reply = await generate_reply(request.message)

    return {
        "reply": reply
    }
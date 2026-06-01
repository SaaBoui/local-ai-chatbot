from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, description="User message sent to the assistant")


class ChatResponse(BaseModel):
    reply: str
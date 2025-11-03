from enum import Enum
from pydantic import BaseModel, Field


class Role(Enum):
    USER = "user"
    ASSISTANT = "assistant"

class Message(BaseModel):
    role: Role
    content: str

class MessageRequest(BaseModel):
    role: Role
    content: str = Field(min_length=2, description="The content of the message")
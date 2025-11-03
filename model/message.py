from enum import Enum


class Role(Enum):
    USER = "user"
    ASSISTANT = "assistant"

class Message:
    role: Role
    content: str
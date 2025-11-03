from typing import List
from model.message import Message


class MessageStore:

    def __init__(self):
        self.messages: dict[int, List[Message]] = {}

message_store = MessageStore()
def get_message_store() -> MessageStore:
    return message_store
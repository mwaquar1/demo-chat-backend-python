from model.message import Message
from store.message_store import MessageStore, get_message_store


class MessageService:
    def __init__(self, message_store: MessageStore):
        self.message_store = message_store

    def add_message(self, session_id: int, message: Message) -> None:
        if session_id not in self.message_store.messages:
            self.message_store.messages[session_id] = []
        self.message_store.messages[session_id].append(message)

    def get_messages(self, session_id: int) -> list | None:
        return self.message_store.messages.get(session_id)

message_service = MessageService(message_store=get_message_store())
def get_message_service() -> MessageService:
    return message_service
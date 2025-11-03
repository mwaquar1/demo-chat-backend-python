from fastapi import APIRouter
from starlette import status

from model.message import MessageRequest

router = APIRouter(
    prefix="/sessions/{session_id}",
    tags=["messages"]
)

@router.post("/messages", status_code=status.HTTP_201_CREATED)
def send_message(session_id: int, message_request: MessageRequest):
    pass
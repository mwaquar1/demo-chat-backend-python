from fastapi import APIRouter, Depends, HTTPException
from starlette import status

from model.message import MessageRequest
from service.MessageService import get_message_service
from service.SessionService import get_session_service

router = APIRouter(
    prefix="/sessions/{session_id}",
    tags=["messages"]
)


@router.post("/messages", status_code=status.HTTP_204_NO_CONTENT)
def send_message(
        session_id: int,
        message_request: MessageRequest,
        session_service=Depends(get_session_service),
        message_service=Depends(get_message_service)
):
    if session_id is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    session = session_service.find_by_id(session_id=session_id)
    if session is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Session not found.")

    message_service.add_message(
        session_id=session_id,
        message=message_request
    )
    return None

@router.get("/messages", status_code=status.HTTP_200_OK)
def get_messages(
        session_id: int,
        session_service=Depends(get_session_service),
        message_service=Depends(get_message_service)
):
    if session_id is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED)

    session = session_service.find_by_id(session_id=session_id)
    if session is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Session not found.")

    messages = message_service.get_messages(session_id=session_id)
    return messages

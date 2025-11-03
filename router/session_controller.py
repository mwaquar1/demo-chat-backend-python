from fastapi import APIRouter, Depends
from starlette import status

from service.SessionService import SessionService, get_session_service
from store.session_store import SessionStore, get_session_store

from model.session import SessionRequest, Session

router = APIRouter(
    prefix='/sessions',
    tags=['sessions']
)


@router.post("/", status_code=status.HTTP_201_CREATED)
def create_session(session_request: SessionRequest, session_service: SessionService = Depends(get_session_service),):
    session = create_or_get_session(session_request.session_user, session_service)
    return session


def create_or_get_session(
        session_user: str,
        session_service: SessionService
) -> Session:
    existing_session = session_service.find_by_user(session_user=session_user.strip().casefold())
    if existing_session:
        return existing_session

    new_session = session_service.create_session(session_user=session_user.strip().casefold())
    return new_session

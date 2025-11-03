from model.session import Session
from store.session_store import SessionStore, get_session_store
from datetime import datetime, timezone


class SessionService:
    def __init__(self, session_store: SessionStore):
        self.session_store = session_store

    def find_by_user(self, session_user: str) -> Session | None:
        for session in self.session_store.sessions:
            if session.session_user == session_user:
                return session
        return None

    def find_by_id(self, session_id: int) -> Session | None:
        for session in self.session_store.sessions:
            if session.session_id == session_id:
                return session
        return None

    def create_session(self, session_user) -> Session:
        session = Session(
            session_id=len(self.session_store.sessions) + 1,
            session_user=session_user,
            created_at=datetime.now(timezone.utc).isoformat()
        )
        self.session_store.sessions.append(session)
        return session

session_service = SessionService(session_store=get_session_store())
def get_session_service() -> SessionService:
    return session_service

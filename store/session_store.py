from typing import List
from datetime import datetime, timezone

from model.session import Session


class SessionStore:

    def __init__(self):
        self.sessions: List[Session] = []

    def find_by_user(self, session_user: str) -> Session | None:
        for session in self.sessions:
            if session.session_user == session_user:
                return session
        return None

    def create_session(self, session_user) -> Session:
        session = Session(
            session_id=len(self.sessions) + 1,
            session_user=session_user,
            created_at=datetime.now(timezone.utc).isoformat()
        )
        self.sessions.append(session)
        return session


session_store = SessionStore()

def get_session_store() -> SessionStore:
    return session_store

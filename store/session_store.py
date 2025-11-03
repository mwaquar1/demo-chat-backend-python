from typing import List
from datetime import datetime, timezone

from model.session import Session


class SessionStore:

    def __init__(self):
        self.sessions: List[Session] = []

session_store = SessionStore()

def get_session_store() -> SessionStore:
    return session_store

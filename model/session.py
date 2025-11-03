from pydantic import BaseModel, Field

class Session(BaseModel):
    session_id: int
    session_user: str
    created_at: str


class SessionRequest(BaseModel):
    session_user: str = Field(min_length=3, description="The userId associated with the session")
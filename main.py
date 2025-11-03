from fastapi import FastAPI
from router.session_controller import router as session_router
from router.message_controller import router as message_router

app = FastAPI()

app.include_router(session_router)
app.include_router(message_router)

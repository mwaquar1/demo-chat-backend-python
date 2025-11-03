from fastapi import FastAPI
from router.session_controller import router as session_router

app = FastAPI()

app.include_router(session_router)

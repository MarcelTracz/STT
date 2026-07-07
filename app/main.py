from fastapi import FastAPI

from app.api.transcribe import router as transcribe_router


app = FastAPI(title="STT API", version="1.0.0")
app.include_router(transcribe_router)

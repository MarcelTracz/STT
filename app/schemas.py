from pydantic import BaseModel, HttpUrl


class TranscribeRequest(BaseModel):
    audio_url: HttpUrl
    language: str = "pl"
    webhook_url: str | None = None


class TranscribeResponse(BaseModel):
    job_id: str
    status: str
    message: str


class TranscribeStatusResponse(BaseModel):
    job_id: str
    status: str
    progress: int | None = None
    transcription: str | None = None
    vtt_content: str | None = None
    created_at: str | None = None
    completed_at: str | None = None
    
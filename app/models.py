from datetime import datetime
from dataclasses import dataclass


@dataclass
class TranscriptionJob:
    job_id: str
    audio_url: str
    language: str
    webhook_url: str | None
    status: str
    created_at: datetime
    completed_at: datetime | None = None
    transcription: str | None = None
    vtt_content: str | None = None
    error: str | None = None
    progress: int = 0
    
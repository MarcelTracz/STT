import uuid

from pydantic import BaseModel, HttpUrl
from fastapi import APIRouter, HTTPException

from app.services.store import get_job
from app.workers.tasks import process_transcription


router = APIRouter(prefix="/api/v1/transcribe", tags=["transcription"])


class TranscribeRequest(BaseModel):
    audio_url: HttpUrl
    language: str = "pl"
    webhook_url: str | None = None


@router.post("")
def create_transcription_job(payload: TranscribeRequest):
    job_id = str(uuid.uuid4())

    task = process_transcription.delay(
        job_id=job_id,
        audio_url=str(payload.audio_url),
        language=payload.language,
        webhook_url=payload.webhook_url,
    )

    return {
        "job_id": job_id,
        "status": "queued",
        "message": "Transcription job created successfully"
    }


@router.get("/{job_id}")
def get_transcription_status(job_id: str):
    state = get_job(job_id)

    if not state:
        raise HTTPException(status_code=404, detail="Job not found")

    return state

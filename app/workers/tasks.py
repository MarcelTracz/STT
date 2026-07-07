import time

from celery import current_task
from datetime import datetime, timezone

from app.celery_app import celery_app
from app.services.logger import MetricsLogger
from app.services.webhook import WebhookService
from app.services.whisper import WhisperService
from app.services.subtitles import SubtitleService
from app.services.downloader import DownloadService
from app.services.store import save_job, get_job, update_job


logger = MetricsLogger()
webhook_service = WebhookService()
download_service = DownloadService()
subtitle_service = SubtitleService()
whisper_service = WhisperService("small")


@celery_app.task(bind=True, name="app.workers.tasks.process_transcription")
def process_transcription(
    self,
    job_id: str,
    audio_url: str,
    language: str = "pl",
    webhook_url: str | None = None,
):
    start = time.time()
    created_at = datetime.now(timezone.utc).isoformat(),

    save_job(job_id, {
        "job_id": job_id,
        "status": "processing",
        "progress": 0
    })

    try:
        current_task.update_state(state="PROGRESS", meta={"progress": 0})

        audio_path = download_service.download(audio_url, job_id)
        update_job(job_id, {"progress": 33})

        result = whisper_service.get_transcription(audio_path, language)
        update_job(job_id, {"progress": 66})

        vtt = subtitle_service.generate_vtt(result["segments"])

        transcription = result["text"]
        word_count = len(transcription.split())

        completed_at = datetime.now(timezone.utc).isoformat()
        processing_time = time.time() - start

        update_job(job_id, {
            "status": "completed",
            "progress": 100,
            "transcription": transcription,
            "vtt_content": vtt,
            "created_at": created_at,
            "completed_at": completed_at,
        })

        logger.log(
            job_id=job_id,
            processing_time=processing_time,
            audio_url=audio_url,
            language=language,
            status="completed",
            word_count=word_count,
            error=None,
        )

        payload = get_job(job_id)

        if webhook_url and webhook_url != "string":
            webhook_service.send(webhook_url, payload)

        return payload

    except Exception as e:
        processing_time = time.time() - start

        update_job(job_id, {
            "status": "failed",
            "progress": 100,
            "created_at": created_at,
            "error": str(e)
        })

        logger.log(
            job_id=job_id,
            processing_time=processing_time,
            audio_url=audio_url,
            language=language,
            status="failed",
            word_count=0,
            error=str(e),
        )

        raise
    
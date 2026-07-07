import json

from pathlib import Path
from datetime import datetime, timezone


class MetricsLogger:
    def __init__(self, log_path: str = "logs/transcription_metrics.log"):
        self.log_path = Path(log_path)
        self.log_path.parent.mkdir(parents=True, exist_ok=True)


    def log(
        self,
        job_id: str,
        processing_time: float,
        audio_url: str,
        language: str,
        status: str,
        word_count: int = 0,
        error: str | None = None,
    ) -> None:
        entry = {
            "job_id": job_id,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "processing_time": processing_time,
            "audio_url": audio_url,
            "language": language,
            "word_count": word_count,
            "status": status,
            "error": error,
        }

        with open(self.log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

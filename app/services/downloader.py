import os
import requests

from pathlib import Path
from urllib.parse import urlparse


class DownloadService:
    def __init__(self, base_dir: str = "audio"):
        self.base_dir = Path(base_dir)
        self.base_dir.mkdir(parents=True, exist_ok=True)


    def download(self, url: str, job_id: str) -> str:
        file_name = self._extract_filename(url, job_id)
        file_path = self.base_dir / file_name

        if file_path.exists():
            return str(file_path)

        with requests.get(url, stream=True, timeout=60) as r:
            r.raise_for_status()

            with open(file_path, "wb") as f:
                for chunk in r.iter_content(chunk_size=1024*1024):
                    if chunk:
                        f.write(chunk)

        return str(file_path)


    def _extract_filename(self, url: str, job_id: str) -> str:
        path = urlparse(url).path
        name = os.path.basename(path)

        if not name:
            name = f"{job_id}.mp3"

        if not name.endswith(".mp3"):
            name += ".mp3"

        return name
    
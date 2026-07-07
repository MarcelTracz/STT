import whisper

from pathlib import Path


class WhisperService:
    def __init__(self, model_name: str = "small"):
        self.model = whisper.load_model(model_name)


    def get_transcription(self, audio_path: str | Path, language: str = "pl") -> dict:
        result = self.model.transcribe(
            str(audio_path),
            language=language,
            fp16=False
        )

        return {
            "text": result["text"].strip(),
            "segments": result["segments"]
        }

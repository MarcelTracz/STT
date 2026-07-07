from datetime import timedelta


class SubtitleService:
    def format_timestamp(self, seconds: float) -> str:
        td = timedelta(seconds=seconds)
        total = td.total_seconds()

        h = int(total // 3600)
        m = int((total % 3600) // 60)
        s = int(total % 60)
        ms = int((total - int(total)) * 1000)

        return f"{h:02}:{m:02}:{s:02}.{ms:03}"

    def generate_vtt(self, segments: list[dict]) -> str:
        lines = ["WEBVTT", ""]

        for seg in segments:
            lines.append(f"{self.format_timestamp(seg['start'])} --> {self.format_timestamp(seg['end'])}")
            lines.append(seg["text"].strip())
            lines.append("")

        return "\n".join(lines)
    
import requests


class WebhookService:
    def send(self, url: str, payload: dict) -> bool:
        if not url:
            return False

        try:
            r = requests.post(url, json=payload, timeout=10)
            
            return 200 <= r.status_code < 300
        
        except Exception:
            return False
        
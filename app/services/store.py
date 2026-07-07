import json
import redis


r = redis.Redis(host="redis", port=6379, decode_responses=True)


def save_job(job_id: str, data: dict):
    r.set(job_id, json.dumps(data))


def get_job(job_id: str):
    data = r.get(job_id)
    
    return json.loads(data) if data else None


def update_job(job_id: str, updates: dict):
    current = get_job(job_id) or {}
    current.update(updates)
    save_job(job_id, current)

# STT Transcription Service

## Project Description

A system for automatic audio transcription and WebVTT subtitle generation.

The application provides a REST API built with FastAPI. Audio processing is performed asynchronously using Celery with Redis as a message broker. Transcription is handled by OpenAI Whisper Small with Polish language support.

Features:
- Create transcription jobs
- Asynchronous audio processing
- Job status and progress tracking
- WebVTT subtitle generation
- Webhook notifications after transcription completion
- Processing metrics logging

## Requirements

- Docker
- Docker Compose

Tech stack:
- Python
- FastAPI
- Celery
- Redis
- OpenAI Whisper Small
- Docker

## Running

Build and start the application:

```bash
docker compose up --build
```

After the application starts, the Swagger UI is available at:

```
http://localhost:8000/docs
```

## Testing

### 1. Create a transcription job

Open Swagger UI and execute:

```
POST /api/v1/transcribe
```

Example request:

```json
{
  "audio_url": "https://static.prsa.pl/86623fd4-a991-43e2-841f-1f42e1ccb2bb.mp3",
  "language": "pl",
  "webhook_url": "https://your-app.com/webhook"
}
```

Example response:

```json
{
  "job_id": "uuid-here",
  "status": "queued",
  "message": "Transcription job created successfully"
}
```

### 2. Check job status

Copy the returned `job_id` and execute:

```
GET /api/v1/transcribe/{job_id}
```

Processing response:

```json
{
  "job_id": "uuid-here",
  "status": "processing",
  "progress": 45
}
```

Completed response:

```json
{
  "job_id": "uuid-here",
  "status": "completed",
  "transcription": "Full transcription...",
  "vtt_content": "WEBVTT\n\n00:00:00.000 --> 00:00:05.000\nFirst sentence...",
  "created_at": "2024-01-15T10:30:00Z",
  "completed_at": "2024-01-15T10:32:15Z"
}
```

### 3. Metrics

Processing metrics are stored in:

```
logs/transcription_metrics.log
```

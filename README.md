# STT Transcription Service

## Project Description

A system for automatic audio transcription and WebVTT subtitle generation.

The application provides a REST API built with FastAPI. Audio processing is performed asynchronously using Celery with Redis as a message broker. Transcription is handled by OpenAI Whisper Small with Polish language support.

Features:
- create transcription jobs,
- asynchronous audio processing,
- job status and progress tracking,
- WebVTT subtitle generation,
- webhook notifications after transcription completion,
- processing metrics logging.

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

Build and start containers:

```bash
docker compose up --build

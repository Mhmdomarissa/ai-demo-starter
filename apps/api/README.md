# API Starter

FastAPI service for AI demos.

## Run

- Local with Docker from project root: `make up`
- Docs: `http://localhost:8000/api/docs`

## Layout

- `app/api/v1/endpoints`: HTTP endpoints
- `app/domains`: business services
- `app/integrations`: provider/storage/vector adapters
- `app/core`: config/logging/exceptions/security
- `app/db`: SQLAlchemy and models
- `app/workers`: background job skeleton

# AI Demo Starter

Reusable full-stack template for fast AI prototypes.

## Structure

- `apps/web`: Next.js App Router frontend (TypeScript, Tailwind, shadcn/ui).
- `apps/api`: FastAPI backend with domain-driven skeleton, SQLAlchemy, Alembic.
- `infra`: Docker Compose stack (web, api, postgres, redis, qdrant, minio).
- `scripts`: Helper scripts for local workflow.
- `docs`: Architecture and extension notes.
- `.env.example`: Environment template.
- `Makefile`: One-command local lifecycle.

## Quick Start

1. Create env file:
   - macOS/Linux: `cp .env.example .env`
   - Windows PowerShell: `Copy-Item .env.example .env`
2. Start everything:
   - `make up`
3. Open apps:
   - Web: `http://localhost:3000`
   - API docs: `http://localhost:8000/api/docs`
4. Apply initial migrations:
   - `make migrate`

## Common Commands

- `make help`
- `make up`
- `make down`
- `make logs`
- `make migrate`
- `make test`
- `make lint`
- `make format`

## Backend Architecture

- `app/api/v1/endpoints`: Thin HTTP controllers.
- `app/domains/<domain>`: Business logic services and schemas.
- `app/integrations`: External systems (AI, storage, vector DB).
- `app/core`: Config, logging, exceptions, security helpers.
- `app/db`: SQLAlchemy base/session/models.
- `app/workers`: Background job skeleton.

## Frontend Architecture

- `src/app`: Routes and layouts.
- `src/features`: Feature modules (auth/chat/files/dashboard).
- `src/components`: Reusable UI and layout.
- `src/lib`: Shared utilities.
- `src/hooks`, `src/types`, `src/config`: App-level contracts and config.

## API Endpoints Included

- `GET /api/v1/health`
- `GET /api/v1/health/ready`
- `POST /api/v1/chat`
- `POST /api/v1/files/upload` (placeholder)

## AI Provider Abstraction

- `AI_PROVIDER` and `AI_MODEL` control active model.
- Current adapter: OpenAI.
- Extension point: add adapters under `app/integrations/ai` and register in factory.

## Feature Flags

- `ENABLE_AUTH`
- `ENABLE_RAG`
- `ENABLE_STORAGE`
- `ENABLE_BACKGROUND_JOBS`

## Notes

- Keep endpoint handlers thin; implement logic in `domains`.
- Keep provider-specific logic inside `integrations`.
- Use this as a base template and customize per project domain.

# Architecture Guide

This repository is a reusable starter for AI-enabled web applications.

## Design Principles

- Keep HTTP endpoints thin and move business logic to domains.
- Isolate provider/service SDK usage in integrations.
- Keep feature toggles env-driven.
- Favor clear placeholders over fake production logic.
- Keep frontend feature modules independent and composable.

## Request Flow

### Example: Chat request

1. User submits input from [apps/web/src/features/chat/components/chat-panel.tsx](../apps/web/src/features/chat/components/chat-panel.tsx).
2. Frontend sends request to `POST /api/v1/chat`.
3. Endpoint [apps/api/app/api/v1/endpoints/chat.py](../apps/api/app/api/v1/endpoints/chat.py) validates payload and delegates to domain service.
4. Domain service [apps/api/app/domains/chat/service.py](../apps/api/app/domains/chat/service.py) coordinates logic and selects AI provider abstraction.
5. Integration factory [apps/api/app/integrations/ai/factory.py](../apps/api/app/integrations/ai/factory.py) returns concrete adapter.
6. Adapter (for example [apps/api/app/integrations/ai/openai_client.py](../apps/api/app/integrations/ai/openai_client.py)) executes provider call.
7. Domain service returns normalized response model to endpoint.
8. Frontend receives typed response and updates UI.

### Example: Health/ready checks

1. Monitoring calls `GET /api/v1/health/ready`.
2. Endpoint [apps/api/app/api/v1/endpoints/health.py](../apps/api/app/api/v1/endpoints/health.py) delegates to health domain.
3. [apps/api/app/domains/health/service.py](../apps/api/app/domains/health/service.py) checks DB/Redis/vector/storage adapters.
4. API returns aggregated readiness status.

## Folder Responsibilities

### Root

- [README.md](../README.md): quick start and operational commands.
- [TEMPLATE_CHECKLIST.md](../TEMPLATE_CHECKLIST.md): copy-and-customize checklist.
- [.env.example](../.env.example): complete environment template.
- [Makefile](../Makefile): common lifecycle commands.

### Frontend (`apps/web`)

- [apps/web/src/app](../apps/web/src/app): Next.js App Router pages/layouts.
- [apps/web/src/features](../apps/web/src/features): project features (auth/chat/files/dashboard).
- [apps/web/src/components](../apps/web/src/components): reusable UI/layout/provider components.
- [apps/web/src/config](../apps/web/src/config): frontend environment/config mapping.
- [apps/web/src/types](../apps/web/src/types): API contracts and shared types.
- [apps/web/src/lib](../apps/web/src/lib): low-level utilities.

### Backend (`apps/api`)

- [apps/api/app/api/v1/endpoints](../apps/api/app/api/v1/endpoints): route handlers only.
- [apps/api/app/domains](../apps/api/app/domains): use-case and business logic.
- [apps/api/app/integrations](../apps/api/app/integrations): provider/storage/vector external adapters.
- [apps/api/app/db](../apps/api/app/db): SQLAlchemy base/session/models.
- [apps/api/app/core](../apps/api/app/core): config, logging, exceptions, security helpers.
- [apps/api/app/workers](../apps/api/app/workers): background job skeleton.
- [apps/api/alembic](../apps/api/alembic): migrations.

### Infrastructure

- [infra/docker-compose.yml](../infra/docker-compose.yml): local full-stack orchestration.
- Services: web, api, postgres, redis, qdrant, minio.

## Customization Points

- Add or replace AI providers in [apps/api/app/integrations/ai](../apps/api/app/integrations/ai).
- Add project-specific domains under [apps/api/app/domains](../apps/api/app/domains).
- Expand models and generate migrations under [apps/api/app/db/models](../apps/api/app/db/models) and [apps/api/alembic/versions](../apps/api/alembic/versions).
- Replace placeholder UI in [apps/web/src/features](../apps/web/src/features).

## What To Avoid

- Do not place business logic directly in endpoint files.
- Do not spread provider-specific SDK calls across domains.
- Do not hardcode environment values inside services/components.
- Do not bypass typed contracts between frontend and backend.

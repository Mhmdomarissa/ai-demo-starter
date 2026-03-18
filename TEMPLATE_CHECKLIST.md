# Template Checklist

Use this checklist each time you copy this repository into a new project.

## 1. Rename and Context

- [ ] Rename project title in [README.md](README.md).
- [ ] Update `PROJECT_NAME` in [.env.example](.env.example) and `.env`.
- [ ] Replace landing page copy in [apps/web/src/app/page.tsx](apps/web/src/app/page.tsx).

## 2. Environment Configuration

- [ ] Copy [.env.example](.env.example) to `.env`.
- [ ] Set `OPENAI_API_KEY` (or project-specific provider keys).
- [ ] Confirm service URLs/ports if your machine uses custom ports.
- [ ] Review feature flags:
  - [ ] `ENABLE_AUTH`
  - [ ] `ENABLE_RAG`
  - [ ] `ENABLE_STORAGE`
  - [ ] `ENABLE_BACKGROUND_JOBS`

## 3. Backend Customization

- [ ] Add or rename domain modules under [apps/api/app/domains](apps/api/app/domains).
- [ ] Keep FastAPI endpoints thin in [apps/api/app/api/v1/endpoints](apps/api/app/api/v1/endpoints).
- [ ] Add provider adapters in [apps/api/app/integrations/ai](apps/api/app/integrations/ai) and register in [apps/api/app/integrations/ai/factory.py](apps/api/app/integrations/ai/factory.py).
- [ ] Add project models under [apps/api/app/db/models](apps/api/app/db/models).
- [ ] Create migrations after model changes:
  - [ ] `make revision m="describe change"`
  - [ ] `make migrate`

## 4. Frontend Customization

- [ ] Add/update routes in [apps/web/src/app](apps/web/src/app).
- [ ] Build project features in [apps/web/src/features](apps/web/src/features).
- [ ] Keep reusable UI in [apps/web/src/components](apps/web/src/components).
- [ ] Keep API contracts synchronized in [apps/web/src/types/api.ts](apps/web/src/types/api.ts).

## 5. Infrastructure and Operations

- [ ] Validate compose services in [infra/docker-compose.yml](infra/docker-compose.yml).
- [ ] Check health endpoints and startup order for any new services.
- [ ] Run full stack:
  - [ ] `make up`
  - [ ] `make logs`
  - [ ] `make down`

## 6. Quality and Consistency

- [ ] Run lint and formatting:
  - [ ] `make lint`
  - [ ] `make format`
- [ ] Run tests:
  - [ ] `make test`
- [ ] Remove temporary placeholders before production handoff.

## 7. Documentation

- [ ] Update [README.md](README.md) quick start and feature summary.
- [ ] Update [docs/architecture.md](docs/architecture.md) if architecture changes.
- [ ] Add project-specific decisions in `docs/`.

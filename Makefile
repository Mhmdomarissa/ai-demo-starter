COMPOSE_FILE=infra/docker-compose.yml
COMPOSE=docker compose -f $(COMPOSE_FILE)

.PHONY: help up down logs restart migrate revision test lint format clean

help:
	@echo "Available commands:"
	@echo "  make up        - Start all services"
	@echo "  make down      - Stop services"
	@echo "  make logs      - Follow logs"
	@echo "  make restart   - Restart services"
	@echo "  make migrate   - Run Alembic upgrade"
	@echo "  make revision  - Create Alembic revision (set m='message')"
	@echo "  make test      - Run backend tests"
	@echo "  make lint      - Run frontend and backend lint"
	@echo "  make format    - Run frontend and backend formatters"
	@echo "  make clean     - Stop and remove volumes"

up:
	$(COMPOSE) --env-file .env up --build -d

down:
	$(COMPOSE) --env-file .env down

logs:
	$(COMPOSE) --env-file .env logs -f --tail=200

restart:
	$(COMPOSE) --env-file .env down
	$(COMPOSE) --env-file .env up --build -d

migrate:
	$(COMPOSE) --env-file .env exec api alembic upgrade head

revision:
	$(COMPOSE) --env-file .env exec api alembic revision --autogenerate -m "$(m)"

test:
	$(COMPOSE) --env-file .env exec api pytest -q

lint:
	$(COMPOSE) --env-file .env exec api ruff check app
	$(COMPOSE) --env-file .env exec web npm run lint

format:
	$(COMPOSE) --env-file .env exec api ruff format app
	$(COMPOSE) --env-file .env exec web npm run format

clean:
	$(COMPOSE) --env-file .env down -v --remove-orphans

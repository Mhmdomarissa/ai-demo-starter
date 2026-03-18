import redis.asyncio as redis
from sqlalchemy import text

from app.core.config import get_settings
from app.db.session import async_session_maker


class HealthService:
    def __init__(self) -> None:
        self.settings = get_settings()

    def liveness(self) -> dict[str, str]:
        return {
            "status": "ok",
            "service": self.settings.project_name,
        }

    async def readiness(self) -> dict[str, object]:
        checks: dict[str, str] = {
            "database": "unknown",
            "redis": "unknown",
            "qdrant": "unknown",
            "minio": "unknown",
        }

        try:
            async with async_session_maker() as session:
                await session.execute(text("SELECT 1"))
            checks["database"] = "ok"
        except Exception:
            checks["database"] = "error"

        try:
            client = redis.from_url(self.settings.redis_url)
            await client.ping()
            await client.aclose()
            checks["redis"] = "ok"
        except Exception:
            checks["redis"] = "error"

        try:
            from app.integrations.vector.qdrant_client import QdrantVectorClient

            qdrant = QdrantVectorClient(self.settings)
            checks["qdrant"] = "ok" if qdrant.health() else "error"
        except Exception:
            checks["qdrant"] = "error"

        try:
            from app.integrations.storage.minio_client import MinioStorageClient

            storage = MinioStorageClient(self.settings)
            if storage.client is None:
                raise RuntimeError("minio client unavailable")
            storage.client.list_buckets()
            checks["minio"] = "ok"
        except Exception:
            checks["minio"] = "error"

        status = "ok" if all(value == "ok" for value in checks.values()) else "degraded"
        return {
            "status": status,
            "checks": checks,
        }

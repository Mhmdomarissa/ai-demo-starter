from fastapi import APIRouter

from app.domains.health.service import HealthService

router = APIRouter(prefix="/health")
service = HealthService()


@router.get("")
async def health() -> dict[str, str]:
    return service.liveness()


@router.get("/ready")
async def ready() -> dict[str, object]:
    return await service.readiness()

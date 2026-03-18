from fastapi import APIRouter, File, UploadFile

from app.domains.files.service import FilesService

router = APIRouter()
service = FilesService()


@router.post("/upload")
async def upload(file: UploadFile = File(...)) -> dict[str, object]:
    return await service.upload_placeholder(file)

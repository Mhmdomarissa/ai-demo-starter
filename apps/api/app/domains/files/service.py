from fastapi import UploadFile

from app.core.config import get_settings


class FilesService:
    def __init__(self) -> None:
        self.settings = get_settings()

    async def upload_placeholder(self, file: UploadFile) -> dict[str, object]:
        if not self.settings.enable_storage:
            return {
                "uploaded": False,
                "reason": "storage_disabled",
            }

        return {
            "uploaded": False,
            "filename": file.filename,
            "content_type": file.content_type,
            "message": "Upload pipeline placeholder. Integrate persistence per project.",
        }

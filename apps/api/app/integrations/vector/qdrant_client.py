from app.core.config import Settings


class QdrantVectorClient:
    def __init__(self, settings: Settings) -> None:
        self.client = None
        try:
            from qdrant_client import QdrantClient

            self.client = QdrantClient(url=settings.qdrant_url)
        except ImportError:
            self.client = None

    def health(self) -> bool:
        if self.client is None:
            return False

        try:
            self.client.get_collections()
            return True
        except Exception:
            return False

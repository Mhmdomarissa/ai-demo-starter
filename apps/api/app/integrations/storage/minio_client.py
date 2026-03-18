from app.core.config import Settings


class MinioStorageClient:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.client = None

        try:
            import boto3
            from botocore.client import Config
        except ImportError:
            return

        endpoint = f"{'https' if settings.minio_secure else 'http'}://{settings.minio_endpoint}"
        self.client = boto3.client(
            "s3",
            endpoint_url=endpoint,
            aws_access_key_id=settings.minio_access_key,
            aws_secret_access_key=settings.minio_secret_key,
            config=Config(signature_version="s3v4"),
            region_name="us-east-1",
        )

    def ensure_bucket(self) -> None:
        if self.client is None:
            return

        buckets = self.client.list_buckets().get("Buckets", [])
        names = {bucket["Name"] for bucket in buckets}
        if self.settings.minio_bucket not in names:
            self.client.create_bucket(Bucket=self.settings.minio_bucket)

import mimetypes
from pathlib import Path
from uuid import uuid4

from app.core.settings import Settings


class MediaService:
    def __init__(self, settings: Settings) -> None:
        self.settings = settings

    def store_bytes(self, *, project_id: str, filename: str, data: bytes) -> tuple[str, str]:
        """Return (bucket_or_root_label, media_key)."""
        safe_name = Path(filename).name or "upload.bin"
        key = f"{project_id}/{uuid4().hex}_{safe_name}"
        if self.settings.media_backend == "minio":
            return self._store_minio(key, data, filename=safe_name)
        return self._store_local(key, data)

    def read_bytes(self, key: str, *, media_bucket: str = "") -> tuple[bytes, str]:
        """Return (data, content_type). Raises FileNotFoundError if missing."""
        if self.settings.media_backend == "minio" or (
            media_bucket and media_bucket not in {"", "local"}
        ):
            return self._read_minio(key, bucket=media_bucket or self.settings.minio_bucket)
        return self._read_local(key)

    def _guess_type(self, key: str) -> str:
        guessed, _ = mimetypes.guess_type(key)
        return guessed or "application/octet-stream"

    def _store_local(self, key: str, data: bytes) -> tuple[str, str]:
        root = Path(self.settings.media_local_root)
        path = root / key
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return ("local", key)

    def _read_local(self, key: str) -> tuple[bytes, str]:
        path = Path(self.settings.media_local_root) / key
        if not path.is_file():
            raise FileNotFoundError(key)
        return path.read_bytes(), self._guess_type(key)

    def _store_minio(self, key: str, data: bytes, *, filename: str) -> tuple[str, str]:
        client = self._minio_client()
        bucket = self.settings.minio_bucket
        if not client.bucket_exists(bucket):
            client.make_bucket(bucket)
        from io import BytesIO

        stream = BytesIO(data)
        client.put_object(
            bucket, key, stream, length=len(data), content_type="application/octet-stream"
        )
        return (bucket, key)

    def _read_minio(self, key: str, *, bucket: str) -> tuple[bytes, str]:
        client = self._minio_client()
        try:
            response = client.get_object(bucket, key)
        except Exception as exc:  # noqa: BLE001
            raise FileNotFoundError(key) from exc
        try:
            data = response.read()
        finally:
            response.close()
            response.release_conn()
        return data, self._guess_type(key)

    def _minio_client(self):
        try:
            from minio import Minio
        except ImportError as exc:  # pragma: no cover
            raise RuntimeError("minio package required when media_backend=minio") from exc
        return Minio(
            self.settings.minio_endpoint,
            access_key=self.settings.minio_access_key,
            secret_key=self.settings.minio_secret_key,
            secure=self.settings.minio_secure,
        )

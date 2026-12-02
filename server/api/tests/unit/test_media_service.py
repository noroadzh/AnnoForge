from pathlib import Path

import pytest

from app.core.settings import Settings
from app.services.media_service import MediaService


def test_store_and_read_local_bytes(tmp_path: Path) -> None:
    settings = Settings(
        jwt_secret="unit-test-secret-key-32bytes-min!",
        media_backend="local",
        media_local_root=str(tmp_path),
    )
    svc = MediaService(settings)
    bucket, key = svc.store_bytes(project_id="p1", filename="a.png", data=b"\x89PNG")
    assert bucket == "local"
    data, content_type = svc.read_bytes(key, media_bucket=bucket)
    assert data == b"\x89PNG"
    assert content_type.startswith("image/") or content_type == "application/octet-stream"


def test_read_missing_raises(tmp_path: Path) -> None:
    settings = Settings(
        jwt_secret="unit-test-secret-key-32bytes-min!",
        media_backend="local",
        media_local_root=str(tmp_path),
    )
    with pytest.raises(FileNotFoundError):
        MediaService(settings).read_bytes("missing/key.bin", media_bucket="local")


def test_store_minio_uses_client(monkeypatch: pytest.MonkeyPatch) -> None:
    settings = Settings(
        jwt_secret="unit-test-secret-key-32bytes-min!",
        media_backend="minio",
        minio_bucket="annoforge",
    )
    put_calls: list[tuple] = []

    class FakeMinio:
        def bucket_exists(self, bucket: str) -> bool:
            assert bucket == "annoforge"
            return True

        def put_object(self, bucket, key, stream, length, content_type):
            put_calls.append((bucket, key, stream.read(), length, content_type))

    svc = MediaService(settings)
    monkeypatch.setattr(svc, "_minio_client", lambda: FakeMinio())
    bucket, key = svc.store_bytes(project_id="p1", filename="a.png", data=b"png-bytes")
    assert bucket == "annoforge"
    assert key.startswith("p1/")
    assert put_calls[0][0] == "annoforge"
    assert put_calls[0][2] == b"png-bytes"
    assert put_calls[0][3] == len(b"png-bytes")

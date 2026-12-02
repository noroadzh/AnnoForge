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

"""Unit tests for SamSegmentAdapter — stub polygon from image_b64."""

import base64
import struct
import zlib

import pytest

from app.adapters.sam import SamSegmentAdapter


def _png_bytes(width: int, height: int) -> bytes:
    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    raw = b"".join(b"\x00" + bytes([255, 0, 0]) * width for _ in range(height))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )


def test_stub_polygon_depends_on_image_size() -> None:
    adapter = SamSegmentAdapter(force_stub=True)
    b64 = base64.b64encode(_png_bytes(200, 100)).decode("ascii")
    out = adapter.predict(
        [{"media_uri": "k", "modality": "image", "extra": {"image_b64": b64}}],
        {},
    )
    assert len(out) == 1
    assert out[0]["ann_type"] == "polygon"
    assert out[0]["model_name"] == "sam-segment"
    points = out[0]["payload"]["points"]
    assert len(points) >= 3
    # Inset ~10% on 200x100 → corners near (20,10)…(180,90)
    xs = [p[0] for p in points]
    ys = [p[1] for p in points]
    assert min(xs) == pytest.approx(20, abs=1)
    assert max(xs) == pytest.approx(180, abs=1)
    assert min(ys) == pytest.approx(10, abs=1)
    assert max(ys) == pytest.approx(90, abs=1)


def test_missing_image_b64_raises() -> None:
    adapter = SamSegmentAdapter(force_stub=True)
    with pytest.raises(ValueError, match="image_b64"):
        adapter.predict(
            [{"media_uri": "k", "modality": "image", "extra": {}}],
            {},
        )

"""Unit tests for YoloDetectAdapter — stub path with image_b64."""

import base64
import struct
import zlib

import pytest

from app.adapters.yolo import YoloDetectAdapter


def _png_bytes(width: int, height: int) -> bytes:
    """Minimal RGB PNG without Pillow."""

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


def test_stub_bbox_depends_on_image_size() -> None:
    adapter = YoloDetectAdapter(force_stub=True)
    png = _png_bytes(200, 100)
    b64 = base64.b64encode(png).decode("ascii")
    out = adapter.predict(
        [{"media_uri": "k", "modality": "image", "extra": {"image_b64": b64}}],
        {},
    )
    assert len(out) == 1
    assert out[0]["ann_type"] == "bbox"
    assert out[0]["model_name"] == "yolo-detect"
    payload = out[0]["payload"]
    # Centered inset ~10% margins — must not equal mock fixed box
    assert payload != {"x": 10, "y": 10, "w": 100, "h": 80}
    assert payload["w"] == pytest.approx(160, abs=1)
    assert payload["h"] == pytest.approx(80, abs=1)


def test_missing_image_b64_raises() -> None:
    adapter = YoloDetectAdapter(force_stub=True)
    with pytest.raises(ValueError, match="image_b64"):
        adapter.predict(
            [{"media_uri": "k", "modality": "image", "extra": {}}],
            {},
        )

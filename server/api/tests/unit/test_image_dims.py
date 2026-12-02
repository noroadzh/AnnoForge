import struct

from app.services.image_dims import meta_with_dims, probe_image_size


def _png(w: int, h: int) -> bytes:
    # Minimal PNG header + IHDR chunk (checksum ignored by probe)
    ihdr = struct.pack(">IIBBBBB", w, h, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + struct.pack(">I", 13) + b"IHDR" + ihdr + b"\x00\x00\x00\x00"


def test_probe_png() -> None:
    assert probe_image_size(_png(320, 240)) == (320, 240)


def test_probe_rejects_short() -> None:
    assert probe_image_size(b"\x89PNG") is None
    assert probe_image_size(b"not-an-image") is None


def test_meta_with_dims_merges() -> None:
    meta = meta_with_dims({"filename": "a.png"}, _png(10, 20))
    assert meta["filename"] == "a.png"
    assert meta["width"] == 10
    assert meta["height"] == 20

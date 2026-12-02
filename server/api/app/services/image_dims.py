"""Lightweight image dimension probes (no Pillow)."""

from __future__ import annotations

import struct


def probe_image_size(data: bytes) -> tuple[int, int] | None:
    """Return (width, height) for PNG/JPEG when headers are parseable."""
    if len(data) < 24:
        return None
    if data.startswith(b"\x89PNG\r\n\x1a\n"):
        # IHDR length(4)+type(4) then width/height big-endian
        if data[12:16] != b"IHDR":
            return None
        width, height = struct.unpack(">II", data[16:24])
        if width <= 0 or height <= 0:
            return None
        return int(width), int(height)
    if data.startswith(b"\xff\xd8"):
        return _jpeg_size(data)
    return None


def _jpeg_size(data: bytes) -> tuple[int, int] | None:
    i = 2
    n = len(data)
    while i + 9 < n:
        if data[i] != 0xFF:
            return None
        marker = data[i + 1]
        i += 2
        if marker in {0xD8, 0xD9}:
            continue
        if i + 2 > n:
            return None
        seg_len = struct.unpack(">H", data[i : i + 2])[0]
        if seg_len < 2 or i + seg_len > n:
            return None
        # SOF0..SOF3, SOF5..SOF7, SOF9..SOF11, SOF13..SOF15
        if marker in {
            0xC0,
            0xC1,
            0xC2,
            0xC3,
            0xC5,
            0xC6,
            0xC7,
            0xC9,
            0xCA,
            0xCB,
            0xCD,
            0xCE,
            0xCF,
        }:
            height, width = struct.unpack(">HH", data[i + 3 : i + 7])
            if width <= 0 or height <= 0:
                return None
            return int(width), int(height)
        i += seg_len
    return None


def meta_with_dims(meta: dict, data: bytes) -> dict:
    """Copy meta and add width/height when probe succeeds."""
    out = dict(meta)
    size = probe_image_size(data)
    if size is None:
        return out
    out["width"], out["height"] = size
    return out

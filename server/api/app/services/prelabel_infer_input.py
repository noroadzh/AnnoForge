from __future__ import annotations

import base64
import shutil
import subprocess
from typing import Any


def _looks_like_still_image(data: bytes) -> bool:
    if len(data) < 8:
        return False
    if data[:3] == b"\xff\xd8\xff":  # JPEG
        return True
    if data[:8] == b"\x89PNG\r\n\x1a\n":  # PNG
        return True
    if data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        return True
    if data[:6] in (b"GIF87a", b"GIF89a"):
        return True
    return False


def extract_poster_frame(media_bytes: bytes) -> bytes:
    """Return still-image bytes suitable for vision prelabel adapters.

    Passes through JPEG/PNG/WebP/GIF. Otherwise requires ``ffmpeg`` on PATH
    to grab the first video frame as MJPEG.
    """
    if _looks_like_still_image(media_bytes):
        return media_bytes
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise ValueError(
            "video prelabel needs a still image or ffmpeg on PATH to extract a frame"
        )
    try:
        proc = subprocess.run(
            [
                ffmpeg,
                "-hide_banner",
                "-loglevel",
                "error",
                "-i",
                "pipe:0",
                "-frames:v",
                "1",
                "-f",
                "image2pipe",
                "-vcodec",
                "mjpeg",
                "pipe:1",
            ],
            input=media_bytes,
            capture_output=True,
            check=False,
            timeout=30,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise ValueError(f"ffmpeg frame extract failed: {exc}") from exc
    if proc.returncode != 0 or not proc.stdout:
        err = (proc.stderr or b"").decode("utf-8", errors="replace").strip()
        raise ValueError(err or "ffmpeg produced no frame")
    return proc.stdout


def build_infer_input(
    *,
    task_id: str,
    modality: str,
    media_key: str,
    meta: dict[str, Any] | None,
    media_bytes: bytes | None,
) -> dict[str, Any]:
    """Build one ML /v1/infer input object for a task."""
    media_uri = media_key or task_id
    meta = meta or {}
    if modality in {"text", "llm_preference"}:
        extra: dict[str, Any] = {}
        if modality == "text":
            text = meta.get("text")
            if isinstance(text, str):
                extra["text"] = text
        else:
            for key in ("prompt", "response_a", "response_b", "text"):
                val = meta.get(key)
                if isinstance(val, str) and val:
                    extra[key] = val
        return {"media_uri": media_uri, "modality": modality, "extra": extra}

    if modality == "audio":
        raise ValueError(
            "audio modality is not supported for image-based prelabel; use text/llm models"
        )

    if media_bytes is None:
        raise ValueError(f"media required for modality {modality}")

    if modality == "video":
        frame = extract_poster_frame(media_bytes)
        return {
            "media_uri": media_uri,
            "modality": "image",
            "extra": {
                "image_b64": base64.b64encode(frame).decode("ascii"),
                "source_modality": "video",
            },
        }

    return {
        "media_uri": media_uri,
        "modality": modality,
        "extra": {"image_b64": base64.b64encode(media_bytes).decode("ascii")},
    }

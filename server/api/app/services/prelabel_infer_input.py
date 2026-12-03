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
    return extract_frame_at(media_bytes, 0.0)


def extract_frame_at(media_bytes: bytes, t: float) -> bytes:
    """Extract a still frame near time ``t`` (seconds).

    Still-image containers pass through. ``t <= 0`` seeks from the start
    (first frame). Requires ``ffmpeg`` for non-image containers.
    """
    if _looks_like_still_image(media_bytes):
        return media_bytes
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise ValueError(
            "video prelabel needs a still image or ffmpeg on PATH to extract a frame"
        )
    seek = max(float(t), 0.0)
    cmd = [
        ffmpeg,
        "-hide_banner",
        "-loglevel",
        "error",
        "-ss",
        f"{seek}",
        "-i",
        "pipe:0",
        "-frames:v",
        "1",
        "-f",
        "image2pipe",
        "-vcodec",
        "mjpeg",
        "pipe:1",
    ]
    try:
        proc = subprocess.run(
            cmd,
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


def stamp_payload_t(payload: dict[str, Any] | None, t: float) -> dict[str, Any]:
    """Copy payload and set video time ``t`` (seconds)."""
    out = dict(payload or {})
    out["t"] = float(t)
    return out


def build_infer_input(
    *,
    task_id: str,
    modality: str,
    media_key: str,
    meta: dict[str, Any] | None,
    media_bytes: bytes | None,
    frame_time: float | None = None,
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
        t = 0.0 if frame_time is None else float(frame_time)
        frame = extract_frame_at(media_bytes, t)
        extra_v: dict[str, Any] = {
            "image_b64": base64.b64encode(frame).decode("ascii"),
            "source_modality": "video",
        }
        if frame_time is not None:
            extra_v["frame_time"] = float(frame_time)
        return {
            "media_uri": media_uri,
            "modality": "image",
            "extra": extra_v,
        }

    return {
        "media_uri": media_uri,
        "modality": modality,
        "extra": {"image_b64": base64.b64encode(media_bytes).decode("ascii")},
    }


MAX_SAMPLE_FRAMES = 30
DEFAULT_SAMPLE_FRAMES = 10


def parse_prelabel_times(params: dict[str, Any] | None) -> list[float] | None:
    """Return ``params.times`` as floats, or None if absent/empty."""
    if not params:
        return None
    raw = params.get("times")
    if not isinstance(raw, list) or not raw:
        return None
    out: list[float] = []
    for item in raw:
        try:
            out.append(float(item))
        except (TypeError, ValueError):
            continue
    return out or None


def resolve_video_frame_times(params: dict[str, Any] | None) -> list[float] | None:
    """Resolve video frame times from explicit ``times`` or uniform sampling.

    Precedence: ``times`` > ``interval_sec`` sampling > None (poster/first frame).
    """
    explicit = parse_prelabel_times(params)
    if explicit:
        return explicit[:MAX_SAMPLE_FRAMES]
    if not params:
        return None
    raw_interval = params.get("interval_sec")
    if raw_interval is None:
        return None
    try:
        interval = float(raw_interval)
    except (TypeError, ValueError):
        return None
    if interval <= 0:
        return None
    try:
        t_start = float(params.get("t_start") or 0)
    except (TypeError, ValueError):
        t_start = 0.0
    t_end: float | None
    if params.get("t_end") is None:
        t_end = None
    else:
        try:
            t_end = float(params["t_end"])
        except (TypeError, ValueError):
            t_end = None
    try:
        max_frames = int(params.get("max_frames") or DEFAULT_SAMPLE_FRAMES)
    except (TypeError, ValueError):
        max_frames = DEFAULT_SAMPLE_FRAMES
    max_frames = max(1, min(max_frames, MAX_SAMPLE_FRAMES))
    out: list[float] = []
    t = t_start
    while len(out) < max_frames:
        if t_end is not None and t > t_end + 1e-9:
            break
        out.append(float(t))
        t += interval
    return out or None

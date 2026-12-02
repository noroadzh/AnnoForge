from __future__ import annotations

import base64
from typing import Any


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

    if media_bytes is None:
        raise ValueError(f"media required for modality {modality}")
    return {
        "media_uri": media_uri,
        "modality": modality,
        "extra": {"image_b64": base64.b64encode(media_bytes).decode("ascii")},
    }

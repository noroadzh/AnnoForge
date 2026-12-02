from __future__ import annotations

import io
import zipfile
from dataclasses import dataclass
from pathlib import Path

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp"}
VIDEO_EXTS = {".mp4", ".webm", ".mov", ".mkv"}
AUDIO_EXTS = {".wav", ".mp3", ".ogg", ".flac", ".m4a"}
ALLOWED_EXTS = IMAGE_EXTS | VIDEO_EXTS | AUDIO_EXTS
MAX_ZIP_BYTES = 100 * 1024 * 1024
MAX_MEMBERS = 200


@dataclass
class ZipMember:
    filename: str
    data: bytes
    modality: str


def modality_for_name(name: str) -> str | None:
    ext = Path(name).suffix.lower()
    if ext in IMAGE_EXTS:
        return "image"
    if ext in VIDEO_EXTS:
        return "video"
    if ext in AUDIO_EXTS:
        return "audio"
    return None


def should_skip_member(name: str) -> bool:
    path = Path(name)
    parts = path.parts
    if any(p.startswith("__MACOSX") for p in parts):
        return True
    if any(p.startswith(".") for p in parts):
        return True
    if name.endswith("/"):
        return True
    return False


def extract_media_members(data: bytes) -> tuple[list[ZipMember], list[str]]:
    if len(data) > MAX_ZIP_BYTES:
        raise ValueError(f"zip too large: {len(data)} > {MAX_ZIP_BYTES}")
    created: list[ZipMember] = []
    skipped: list[str] = []
    with zipfile.ZipFile(io.BytesIO(data)) as zf:
        infos = [i for i in zf.infolist() if not i.is_dir()]
        if len(infos) > MAX_MEMBERS:
            raise ValueError(f"too many zip members: {len(infos)} > {MAX_MEMBERS}")
        for info in infos:
            name = info.filename
            if should_skip_member(name):
                skipped.append(name)
                continue
            modality = modality_for_name(name)
            if modality is None:
                skipped.append(name)
                continue
            raw = zf.read(info)
            created.append(
                ZipMember(filename=Path(name).name, data=raw, modality=modality)
            )
    return created, skipped

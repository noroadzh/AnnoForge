from __future__ import annotations

import io
import zipfile
from pathlib import Path
from typing import Any


def _as_float(value: Any) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _resolve_class_names(
    labels: list[dict[str, Any]] | None,
    tasks: list[dict[str, Any]],
) -> list[str]:
    names: list[str] = []
    seen: set[str] = set()
    if labels:
        for label in labels:
            lid = str(label.get("id") or "").strip()
            if not lid or lid in seen:
                continue
            seen.add(lid)
            names.append(lid)
        return names
    found: set[str] = set()
    for task in tasks:
        if task.get("modality") != "image":
            continue
        for ann in task.get("annotations") or []:
            if ann.get("ann_type") != "bbox":
                continue
            lid = str(ann.get("label_id") or "").strip()
            if lid:
                found.add(lid)
    return sorted(found)


def _yolo_line(
    payload: dict[str, Any], *, width: float, height: float, class_id: int
) -> str | None:
    x = _as_float(payload.get("x"))
    y = _as_float(payload.get("y"))
    w = _as_float(payload.get("w"))
    h = _as_float(payload.get("h"))
    if None in (x, y, w, h) or width <= 0 or height <= 0:
        return None
    assert x is not None and y is not None and w is not None and h is not None
    cx = (x + w / 2.0) / width
    cy = (y + h / 2.0) / height
    nw = w / width
    nh = h / height
    return f"{class_id} {cx:.6f} {cy:.6f} {nw:.6f} {nh:.6f}"


def build_yolo_document(
    project_id: str,
    tasks: list[dict[str, Any]],
    labels: list[dict[str, Any]] | None,
) -> dict[str, Any]:
    classes = _resolve_class_names(labels, tasks)
    name_to_id = {name: idx for idx, name in enumerate(classes)}
    images: list[dict[str, Any]] = []

    for task in tasks:
        if task.get("modality") != "image":
            continue
        meta = task.get("meta_json") or {}
        if not isinstance(meta, dict):
            meta = {}
        width = _as_float(meta.get("width"))
        height = _as_float(meta.get("height"))
        if not width or not height or width <= 0 or height <= 0:
            continue
        lines: list[str] = []
        for ann in task.get("annotations") or []:
            if ann.get("ann_type") != "bbox":
                continue
            lid = str(ann.get("label_id") or "").strip()
            if not lid:
                continue
            if lid not in name_to_id:
                name_to_id[lid] = len(classes)
                classes.append(lid)
            payload = ann.get("payload") or {}
            if not isinstance(payload, dict):
                continue
            line = _yolo_line(
                payload, width=width, height=height, class_id=name_to_id[lid]
            )
            if line:
                lines.append(line)
        images.append(
            {
                "file_name": str(task.get("media_key") or ""),
                "width": int(width),
                "height": int(height),
                "lines": lines,
            }
        )

    return {
        "format": "yolo-darknet-txt",
        "project_id": project_id,
        "classes": classes,
        "images": images,
    }


def _label_stem(file_name: str, index: int) -> str:
    stem = Path(file_name).stem or f"image_{index}"
    safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in stem)
    return safe or f"image_{index}"


def build_yolo_zip_bytes(doc: dict[str, Any]) -> bytes:
    """Pack classes.txt + labels/<stem>.txt from a YOLO document."""
    buf = io.BytesIO()
    classes = [str(c) for c in (doc.get("classes") or [])]
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("classes.txt", "\n".join(classes) + ("\n" if classes else ""))
        for idx, image in enumerate(doc.get("images") or []):
            if not isinstance(image, dict):
                continue
            stem = _label_stem(str(image.get("file_name") or ""), idx + 1)
            lines = image.get("lines") or []
            body = "\n".join(str(line) for line in lines)
            if body:
                body += "\n"
            zf.writestr(f"labels/{stem}.txt", body)
    return buf.getvalue()

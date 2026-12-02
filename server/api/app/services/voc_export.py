from __future__ import annotations

import io
import zipfile
from pathlib import Path
from typing import Any
from xml.etree.ElementTree import Element, SubElement, tostring


def _as_float(value: Any) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _label_stem(file_name: str, index: int) -> str:
    stem = Path(file_name).stem or f"image_{index}"
    safe = "".join(c if c.isalnum() or c in "-_" else "_" for c in stem)
    return safe or f"image_{index}"


def _bbox_object(label: str, payload: dict[str, Any]) -> Element | None:
    x = _as_float(payload.get("x"))
    y = _as_float(payload.get("y"))
    w = _as_float(payload.get("w"))
    h = _as_float(payload.get("h"))
    if None in (x, y, w, h):
        return None
    assert x is not None and y is not None and w is not None and h is not None
    obj = Element("object")
    SubElement(obj, "name").text = label
    SubElement(obj, "pose").text = "Unspecified"
    SubElement(obj, "truncated").text = "0"
    SubElement(obj, "difficult").text = "0"
    bnd = SubElement(obj, "bndbox")
    SubElement(bnd, "xmin").text = str(int(round(x)))
    SubElement(bnd, "ymin").text = str(int(round(y)))
    SubElement(bnd, "xmax").text = str(int(round(x + w)))
    SubElement(bnd, "ymax").text = str(int(round(y + h)))
    return obj


def build_voc_annotation_xml(
    *,
    file_name: str,
    width: int,
    height: int,
    objects: list[Element],
) -> str:
    root = Element("annotation")
    SubElement(root, "folder").text = "JPEGImages"
    SubElement(root, "filename").text = Path(file_name).name or file_name
    size = SubElement(root, "size")
    SubElement(size, "width").text = str(width)
    SubElement(size, "height").text = str(height)
    SubElement(size, "depth").text = "3"
    SubElement(root, "segmented").text = "0"
    for obj in objects:
        root.append(obj)
    return tostring(root, encoding="unicode")


def build_voc_document(
    project_id: str,
    tasks: list[dict[str, Any]],
) -> dict[str, Any]:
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
        objects: list[Element] = []
        for ann in task.get("annotations") or []:
            if ann.get("ann_type") != "bbox":
                continue
            lid = str(ann.get("label_id") or "").strip() or "object"
            payload = ann.get("payload") or {}
            if not isinstance(payload, dict):
                continue
            obj = _bbox_object(lid, payload)
            if obj is not None:
                objects.append(obj)
        file_name = str(task.get("media_key") or "")
        xml = build_voc_annotation_xml(
            file_name=file_name,
            width=int(width),
            height=int(height),
            objects=objects,
        )
        images.append(
            {
                "file_name": file_name,
                "width": int(width),
                "height": int(height),
                "xml": xml,
            }
        )
    return {
        "format": "pascal-voc-xml",
        "project_id": project_id,
        "images": images,
    }


def build_voc_zip_bytes(doc: dict[str, Any]) -> bytes:
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for idx, image in enumerate(doc.get("images") or []):
            if not isinstance(image, dict):
                continue
            stem = _label_stem(str(image.get("file_name") or ""), idx + 1)
            xml = str(image.get("xml") or "")
            zf.writestr(f"Annotations/{stem}.xml", xml)
    return buf.getvalue()

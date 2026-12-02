from __future__ import annotations

from typing import Any


def _as_float(value: Any) -> float | None:
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _bbox_from_payload(payload: dict[str, Any]) -> tuple[list[float], float] | None:
    x = _as_float(payload.get("x"))
    y = _as_float(payload.get("y"))
    w = _as_float(payload.get("w"))
    h = _as_float(payload.get("h"))
    if x is None or y is None or w is None or h is None:
        return None
    return [x, y, w, h], w * h


def _polygon_from_payload(payload: dict[str, Any]) -> tuple[list[float], list[float], float] | None:
    points = payload.get("points")
    if not isinstance(points, list) or len(points) < 3:
        return None
    flat: list[float] = []
    xs: list[float] = []
    ys: list[float] = []
    for pt in points:
        if not isinstance(pt, (list, tuple)) or len(pt) < 2:
            return None
        x = _as_float(pt[0])
        y = _as_float(pt[1])
        if x is None or y is None:
            return None
        flat.extend([x, y])
        xs.append(x)
        ys.append(y)
    min_x, max_x = min(xs), max(xs)
    min_y, max_y = min(ys), max(ys)
    w = max_x - min_x
    h = max_y - min_y
    return flat, [min_x, min_y, w, h], w * h


def _resolve_categories(
    labels: list[dict[str, Any]] | None,
    tasks: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    name_to_id: dict[str, int] = {}
    categories: list[dict[str, Any]] = []

    if labels:
        for label in labels:
            lid = str(label.get("id") or "").strip()
            if not lid or lid in name_to_id:
                continue
            cat_id = len(categories) + 1
            name_to_id[lid] = cat_id
            display = str(label.get("name") or lid)
            categories.append({"id": cat_id, "name": display, "supercategory": ""})
        return categories, name_to_id

    for task in tasks:
        if task.get("modality") != "image":
            continue
        for ann in task.get("annotations") or []:
            lid = str(ann.get("label_id") or "").strip()
            if not lid or lid in name_to_id:
                continue
            cat_id = len(categories) + 1
            name_to_id[lid] = cat_id
            categories.append({"id": cat_id, "name": lid, "supercategory": ""})
    return categories, name_to_id


def build_coco_document(
    project_id: str,
    tasks: list[dict[str, Any]],
    labels: list[dict[str, Any]] | None,
) -> dict[str, Any]:
    categories, name_to_id = _resolve_categories(labels, tasks)
    images: list[dict[str, Any]] = []
    annotations: list[dict[str, Any]] = []

    for task in tasks:
        if task.get("modality") != "image":
            continue
        image_id = len(images) + 1
        meta = task.get("meta_json") or {}
        if not isinstance(meta, dict):
            meta = {}
        width = _as_float(meta.get("width"))
        height = _as_float(meta.get("height"))
        images.append(
            {
                "id": image_id,
                "file_name": str(task.get("media_key") or ""),
                "width": int(width) if width and width > 0 else 0,
                "height": int(height) if height and height > 0 else 0,
            }
        )
        for ann in task.get("annotations") or []:
            lid = str(ann.get("label_id") or "").strip()
            if not lid:
                continue
            if lid not in name_to_id:
                cat_id = len(categories) + 1
                name_to_id[lid] = cat_id
                categories.append({"id": cat_id, "name": lid, "supercategory": ""})
            category_id = name_to_id[lid]
            ann_type = ann.get("ann_type")
            payload = ann.get("payload") or {}
            if not isinstance(payload, dict):
                continue
            if ann_type == "bbox":
                mapped = _bbox_from_payload(payload)
                if mapped is None:
                    continue
                bbox, area = mapped
                segmentation: list[Any] = []
            elif ann_type in {"polygon", "segmentation"}:
                mapped_poly = _polygon_from_payload(payload)
                if mapped_poly is None:
                    continue
                flat, bbox, area = mapped_poly
                segmentation = [flat]
            else:
                continue
            annotations.append(
                {
                    "id": len(annotations) + 1,
                    "image_id": image_id,
                    "category_id": category_id,
                    "bbox": bbox,
                    "area": area,
                    "iscrowd": 0,
                    "segmentation": segmentation,
                }
            )

    return {
        "info": {
            "description": f"AnnoForge export ({project_id})",
            "version": "1.0",
        },
        "licenses": [],
        "images": images,
        "categories": categories,
        "annotations": annotations,
    }

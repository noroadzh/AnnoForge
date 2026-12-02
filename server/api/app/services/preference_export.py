from __future__ import annotations

from typing import Any


def build_preference_document(
    project_id: str,
    tasks: list[dict[str, Any]],
) -> dict[str, Any]:
    items: list[dict[str, Any]] = []
    for task in tasks:
        meta = task.get("meta_json") or {}
        if not isinstance(meta, dict):
            meta = {}
        pairs: list[dict[str, Any]] = []
        ranks: list[dict[str, Any]] = []
        for ann in task.get("annotations") or []:
            ann_type = ann.get("ann_type")
            payload = ann.get("payload") or {}
            if not isinstance(payload, dict):
                continue
            row = {
                "id": ann.get("id"),
                "source": ann.get("source"),
                "status": ann.get("status"),
                "payload": payload,
            }
            if ann_type == "preference_pair":
                pairs.append(row)
            elif ann_type == "preference_rank":
                ranks.append(row)
        modality = task.get("modality")
        if not pairs and not ranks and modality != "llm_preference":
            continue
        items.append(
            {
                "task_id": task.get("id"),
                "modality": modality,
                "prompt": meta.get("prompt"),
                "response_a": meta.get("response_a"),
                "response_b": meta.get("response_b"),
                "meta": {
                    k: v
                    for k, v in meta.items()
                    if isinstance(k, str) and k.startswith("response_")
                },
                "pairs": pairs,
                "ranks": ranks,
            }
        )
    return {
        "format": "annoforge-preference-v1",
        "project_id": project_id,
        "items": items,
    }

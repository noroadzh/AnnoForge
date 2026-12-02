from app.services.preference_export import build_preference_document


def test_build_preference_document_includes_pair_and_rank() -> None:
    doc = build_preference_document(
        "p1",
        [
            {
                "id": "t1",
                "modality": "llm_preference",
                "meta_json": {
                    "prompt": "Q?",
                    "response_a": "A",
                    "response_b": "B",
                },
                "annotations": [
                    {
                        "id": "a1",
                        "ann_type": "preference_pair",
                        "source": "human",
                        "status": "draft",
                        "payload": {
                            "a_ref": "response_a",
                            "b_ref": "response_b",
                            "chosen": "a",
                        },
                    },
                    {
                        "id": "a2",
                        "ann_type": "preference_rank",
                        "source": "human",
                        "status": "draft",
                        "payload": {"order": ["response_a", "response_b"]},
                    },
                ],
            }
        ],
    )
    assert doc["format"] == "annoforge-preference-v1"
    assert len(doc["items"]) == 1
    item = doc["items"][0]
    assert item["pairs"][0]["payload"]["chosen"] == "a"
    assert item["ranks"][0]["payload"]["order"] == ["response_a", "response_b"]


def test_skips_non_preference_tasks() -> None:
    doc = build_preference_document(
        "p1",
        [
            {
                "id": "t2",
                "modality": "image",
                "meta_json": {},
                "annotations": [
                    {
                        "ann_type": "bbox",
                        "payload": {"x": 1, "y": 1, "w": 2, "h": 2},
                    }
                ],
            }
        ],
    )
    assert doc["items"] == []

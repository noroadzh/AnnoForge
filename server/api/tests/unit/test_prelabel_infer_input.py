import base64

import pytest

from app.services.prelabel_infer_input import build_infer_input


def test_text_modality_uses_meta_without_media() -> None:
    inp = build_infer_input(
        task_id="t1",
        modality="text",
        media_key="",
        meta={"text": "hello"},
        media_bytes=None,
    )
    assert inp["modality"] == "text"
    assert inp["extra"]["text"] == "hello"
    assert "image_b64" not in inp["extra"]


def test_llm_preference_copies_pair_meta() -> None:
    inp = build_infer_input(
        task_id="t1",
        modality="llm_preference",
        media_key="",
        meta={"prompt": "Q", "response_a": "A", "response_b": "B"},
        media_bytes=None,
    )
    assert inp["extra"]["prompt"] == "Q"
    assert inp["extra"]["response_a"] == "A"


def test_image_requires_bytes() -> None:
    with pytest.raises(ValueError, match="media required"):
        build_infer_input(
            task_id="t1",
            modality="image",
            media_key="a.jpg",
            meta={},
            media_bytes=None,
        )
    raw = b"abc"
    inp = build_infer_input(
        task_id="t1",
        modality="image",
        media_key="a.jpg",
        meta={},
        media_bytes=raw,
    )
    assert inp["extra"]["image_b64"] == base64.b64encode(raw).decode("ascii")

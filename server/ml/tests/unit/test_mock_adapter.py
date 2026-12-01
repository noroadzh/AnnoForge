"""Unit tests for MockDetectAdapter — spec: ml-infer."""

from app.adapters.mock import MockDetectAdapter


def test_mock_predict_returns_bbox_for_image() -> None:
    # U-ML-01
    adapter = MockDetectAdapter()
    out = adapter.predict(
        [{"media_uri": "s3://b/a.jpg", "modality": "image"}],
        {},
    )
    assert len(out) == 1
    assert out[0]["ann_type"] == "bbox"
    assert out[0]["status"] == "candidate"
    assert out[0]["model_name"] == "mock-detect"
    assert out[0]["payload"]["w"] == 100


def test_mock_predict_skips_non_image() -> None:
    # U-ML-02
    adapter = MockDetectAdapter()
    out = adapter.predict(
        [{"media_uri": "x", "modality": "text"}],
        {},
    )
    assert out == []

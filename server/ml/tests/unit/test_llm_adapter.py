from app.adapters.llm import LlmPreferenceAdapter


def test_stub_preference_pair() -> None:
    adapter = LlmPreferenceAdapter()
    out = adapter.predict(
        [{"media_uri": "k", "modality": "image"}],
        {},
    )
    assert len(out) == 1
    assert out[0]["ann_type"] == "preference_pair"
    assert out[0]["model_name"] == "llm-preference"
    assert out[0]["payload"]["chosen"] in {"a", "b", "tie"}
    assert out[0]["status"] == "candidate"


def test_skips_unsupported_modality() -> None:
    adapter = LlmPreferenceAdapter()
    out = adapter.predict(
        [{"media_uri": "k", "modality": "audio"}],
        {},
    )
    assert out == []

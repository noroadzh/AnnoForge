from app.adapters.llm import LlmPreferenceAdapter
from app.adapters.mock import MockDetectAdapter
from app.adapters.sam import SamSegmentAdapter
from app.adapters.yolo import YoloDetectAdapter

_yolo = YoloDetectAdapter()
_sam = SamSegmentAdapter()
_llm = LlmPreferenceAdapter()

ADAPTERS = {
    MockDetectAdapter.name: MockDetectAdapter(),
    _yolo.name: _yolo,
    _sam.name: _sam,
    _llm.name: _llm,
}


def list_models() -> list[dict]:
    models: list[dict] = []
    for a in ADAPTERS.values():
        entry: dict = {"name": a.name, "modalities": sorted(a.modalities)}
        mode = getattr(a, "mode", None)
        if mode is not None:
            entry["mode"] = mode
        models.append(entry)
    return models


def get_adapter(name: str):
    return ADAPTERS.get(name)

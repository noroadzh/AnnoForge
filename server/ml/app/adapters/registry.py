from app.adapters.mock import MockDetectAdapter

ADAPTERS = {
    MockDetectAdapter.name: MockDetectAdapter(),
}


def list_models() -> list[dict]:
    return [
        {"name": a.name, "modalities": sorted(a.modalities)}
        for a in ADAPTERS.values()
    ]


def get_adapter(name: str):
    return ADAPTERS.get(name)

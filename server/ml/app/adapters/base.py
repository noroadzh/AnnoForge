from typing import Any, Protocol


class PredictAdapter(Protocol):
    name: str
    modalities: set[str]

    def predict(self, inputs: list[dict[str, Any]], params: dict[str, Any]) -> list[dict[str, Any]]:
        ...

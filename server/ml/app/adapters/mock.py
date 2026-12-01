from typing import Any


class MockDetectAdapter:
    name = "mock-detect"
    modalities = {"image"}

    def predict(self, inputs: list[dict[str, Any]], params: dict[str, Any]) -> list[dict[str, Any]]:
        results: list[dict[str, Any]] = []
        for item in inputs:
            if item.get("modality", "image") not in self.modalities:
                continue
            results.append(
                {
                    "label_id": "mock",
                    "ann_type": "bbox",
                    "payload": {"x": 10, "y": 10, "w": 100, "h": 80},
                    "source": "model",
                    "model_name": self.name,
                    "status": "candidate",
                }
            )
        return results

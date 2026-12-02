from typing import Any


class LlmPreferenceAdapter:
    name = "llm-preference"
    modalities = {"image", "text", "llm_preference"}

    @property
    def mode(self) -> str:
        return "stub"

    def predict(self, inputs: list[dict[str, Any]], params: dict[str, Any]) -> list[dict[str, Any]]:
        results: list[dict[str, Any]] = []
        chosen = str(params.get("chosen") or "a")
        if chosen not in {"a", "b", "tie"}:
            chosen = "a"
        for item in inputs:
            modality = item.get("modality", "image")
            if modality not in self.modalities:
                continue
            results.append(
                {
                    "label_id": "llm",
                    "ann_type": "preference_pair",
                    "payload": {
                        "a_ref": "response_a",
                        "b_ref": "response_b",
                        "chosen": chosen,
                    },
                    "source": "model",
                    "model_name": self.name,
                    "status": "candidate",
                }
            )
        return results

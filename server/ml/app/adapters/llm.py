from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from typing import Any


class LlmPreferenceAdapter:
    name = "llm-preference"
    modalities = {"image", "text", "llm_preference"}

    @property
    def mode(self) -> str:
        if os.environ.get("LLM_API_KEY") and os.environ.get("LLM_BASE_URL"):
            return "real"
        return "stub"

    def predict(self, inputs: list[dict[str, Any]], params: dict[str, Any]) -> list[dict[str, Any]]:
        if self.mode == "real":
            return self._predict_real(inputs, params)
        return self._predict_stub(inputs, params)

    def _predict_stub(
        self, inputs: list[dict[str, Any]], params: dict[str, Any]
    ) -> list[dict[str, Any]]:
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

    def _predict_real(
        self, inputs: list[dict[str, Any]], params: dict[str, Any]
    ) -> list[dict[str, Any]]:
        base = os.environ["LLM_BASE_URL"].rstrip("/")
        key = os.environ["LLM_API_KEY"]
        model = os.environ.get("LLM_MODEL", "gpt-4o-mini")
        results: list[dict[str, Any]] = []
        for item in inputs:
            modality = item.get("modality", "image")
            if modality not in self.modalities:
                continue
            prompt = str(item.get("text") or item.get("prompt") or params.get("prompt") or "")
            a = str(params.get("response_a") or item.get("response_a") or "A")
            b = str(params.get("response_b") or item.get("response_b") or "B")
            chosen = self._call_chat(base, key, model, prompt, a, b)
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

    def _call_chat(
        self, base: str, key: str, model: str, prompt: str, a: str, b: str
    ) -> str:
        body = {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": "Reply with exactly one token: a, b, or tie.",
                },
                {
                    "role": "user",
                    "content": f"Prompt:\n{prompt}\n\nResponse A:\n{a}\n\nResponse B:\n{b}",
                },
            ],
            "temperature": 0,
        }
        req = urllib.request.Request(
            f"{base}/chat/completions",
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {key}",
                "Content-Type": "application/json",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=60) as resp:
                payload = json.loads(resp.read().decode("utf-8"))
        except urllib.error.URLError:
            return "a"
        text = (
            payload.get("choices", [{}])[0]
            .get("message", {})
            .get("content", "a")
            .strip()
            .lower()
        )
        if text.startswith("b"):
            return "b"
        if text.startswith("tie"):
            return "tie"
        return "a"

import base64
import io
import os
from typing import Any


class SamSegmentAdapter:
    name = "sam-segment"
    modalities = {"image"}

    def __init__(self, *, force_stub: bool | None = None) -> None:
        if force_stub is None:
            force_stub = not self._can_run_real()
        self.force_stub = force_stub

    @property
    def mode(self) -> str:
        return "stub" if self.force_stub else "real"

    @staticmethod
    def _can_run_real() -> bool:
        weights = os.environ.get("SAM_WEIGHTS", "").strip()
        if not weights:
            return False
        try:
            import ultralytics  # noqa: F401
        except ImportError:
            return False
        return True

    def predict(self, inputs: list[dict[str, Any]], params: dict[str, Any]) -> list[dict[str, Any]]:
        results: list[dict[str, Any]] = []
        for item in inputs:
            if item.get("modality", "image") not in self.modalities:
                continue
            extra = item.get("extra") or {}
            b64 = extra.get("image_b64")
            if not b64 or not isinstance(b64, str):
                raise ValueError("image_b64 is required for sam-segment")
            raw = base64.b64decode(b64, validate=False)
            if self.force_stub:
                results.append(self._stub_annotation(raw))
            else:
                results.extend(self._real_predict(raw, params))
        return results

    def _stub_annotation(self, image_bytes: bytes) -> dict[str, Any]:
        width, height = _image_size(image_bytes)
        x0 = int(width * 0.1)
        y0 = int(height * 0.1)
        x1 = int(width * 0.9)
        y1 = int(height * 0.9)
        points = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
        return {
            "label_id": "sam",
            "ann_type": "polygon",
            "payload": {"points": points},
            "source": "model",
            "model_name": self.name,
            "status": "candidate",
        }

    def _real_predict(self, image_bytes: bytes, _params: dict[str, Any]) -> list[dict[str, Any]]:
        """Best-effort SAM via ultralytics; falls back to stub on failure."""
        try:
            from ultralytics import SAM
            from PIL import Image

            weights = os.environ["SAM_WEIGHTS"]
            model = SAM(weights)
            img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            preds = model.predict(img, verbose=False)
            out: list[dict[str, Any]] = []
            for pred in preds:
                if pred.masks is None:
                    continue
                # Approximate each mask by its xyxy box as a rectangle polygon
                boxes = pred.boxes
                if boxes is None:
                    continue
                for box in boxes:
                    x1, y1, x2, y2 = box.xyxy[0].tolist()
                    points = [
                        [int(x1), int(y1)],
                        [int(x2), int(y1)],
                        [int(x2), int(y2)],
                        [int(x1), int(y2)],
                    ]
                    out.append(
                        {
                            "label_id": "sam",
                            "ann_type": "polygon",
                            "payload": {"points": points},
                            "source": "model",
                            "model_name": self.name,
                            "status": "candidate",
                        }
                    )
            return out or [self._stub_annotation(image_bytes)]
        except Exception:
            return [self._stub_annotation(image_bytes)]


def _image_size(image_bytes: bytes) -> tuple[int, int]:
    from PIL import Image

    with Image.open(io.BytesIO(image_bytes)) as img:
        return img.size

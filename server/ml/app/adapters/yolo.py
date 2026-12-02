import base64
import io
import os
from typing import Any


class YoloDetectAdapter:
    name = "yolo-detect"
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
        weights = os.environ.get("YOLO_WEIGHTS", "").strip()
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
                raise ValueError("image_b64 is required for yolo-detect")
            raw = base64.b64decode(b64, validate=False)
            if self.force_stub:
                results.append(self._stub_annotation(raw))
            else:
                results.extend(self._real_predict(raw, params))
        return results

    def _stub_annotation(self, image_bytes: bytes) -> dict[str, Any]:
        width, height = _image_size(image_bytes)
        # ~10% inset — depends on dimensions (not mock's fixed box)
        x = int(width * 0.1)
        y = int(height * 0.1)
        w = max(1, int(width * 0.8))
        h = max(1, int(height * 0.8))
        return {
            "label_id": "yolo",
            "ann_type": "bbox",
            "payload": {"x": x, "y": y, "w": w, "h": h},
            "source": "model",
            "model_name": self.name,
            "status": "candidate",
        }

    def _real_predict(self, image_bytes: bytes, params: dict[str, Any]) -> list[dict[str, Any]]:
        from ultralytics import YOLO

        weights = os.environ["YOLO_WEIGHTS"]
        model = YOLO(weights)
        conf = float(params.get("conf", 0.25))
        # ultralytics accepts file-like / ndarray; use path via BytesIO + PIL
        from PIL import Image

        img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
        preds = model.predict(img, conf=conf, verbose=False)
        out: list[dict[str, Any]] = []
        for pred in preds:
            names = pred.names or {}
            boxes = pred.boxes
            if boxes is None:
                continue
            for box in boxes:
                xyxy = box.xyxy[0].tolist()
                x1, y1, x2, y2 = xyxy
                cls_id = int(box.cls[0].item()) if box.cls is not None else 0
                label = str(names.get(cls_id, cls_id))
                out.append(
                    {
                        "label_id": label,
                        "ann_type": "bbox",
                        "payload": {
                            "x": int(x1),
                            "y": int(y1),
                            "w": max(1, int(x2 - x1)),
                            "h": max(1, int(y2 - y1)),
                        },
                        "source": "model",
                        "model_name": self.name,
                        "status": "candidate",
                    }
                )
        return out


def _image_size(image_bytes: bytes) -> tuple[int, int]:
    from PIL import Image

    with Image.open(io.BytesIO(image_bytes)) as img:
        return img.size

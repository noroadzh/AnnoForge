import base64
import struct
import zlib

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def _png_bytes(width: int, height: int) -> bytes:
    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    raw = b"".join(b"\x00" + bytes([0, 128, 255]) * width for _ in range(height))
    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", ihdr)
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )


def test_health_and_models() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    models = client.get("/v1/models").json()["models"]
    names = {m["name"] for m in models}
    assert "mock-detect" in names
    assert "yolo-detect" in names
    assert "sam-segment" in names
    assert "llm-preference" in names
    yolo = next(m for m in models if m["name"] == "yolo-detect")
    assert yolo.get("mode") in {"stub", "real"}
    sam = next(m for m in models if m["name"] == "sam-segment")
    assert sam.get("mode") in {"stub", "real"}
    llm = next(m for m in models if m["name"] == "llm-preference")
    assert llm.get("mode") == "stub"


def test_mock_infer() -> None:
    resp = client.post(
        "/v1/infer",
        json={
            "model": "mock-detect",
            "inputs": [{"media_uri": "s3://bucket/a.jpg", "modality": "image"}],
        },
    )
    assert resp.status_code == 200
    anns = resp.json()["annotations"]
    assert len(anns) == 1
    assert anns[0]["ann_type"] == "bbox"
    assert anns[0]["status"] == "candidate"


def test_yolo_stub_infer() -> None:
    b64 = base64.b64encode(_png_bytes(200, 100)).decode("ascii")
    resp = client.post(
        "/v1/infer",
        json={
            "model": "yolo-detect",
            "inputs": [
                {
                    "media_uri": "k",
                    "modality": "image",
                    "extra": {"image_b64": b64},
                }
            ],
        },
    )
    assert resp.status_code == 200
    anns = resp.json()["annotations"]
    assert len(anns) == 1
    assert anns[0]["payload"] != {"x": 10, "y": 10, "w": 100, "h": 80}


def test_yolo_missing_b64() -> None:
    resp = client.post(
        "/v1/infer",
        json={
            "model": "yolo-detect",
            "inputs": [{"media_uri": "k", "modality": "image"}],
        },
    )
    assert resp.status_code == 400


def test_sam_stub_infer() -> None:
    b64 = base64.b64encode(_png_bytes(200, 100)).decode("ascii")
    resp = client.post(
        "/v1/infer",
        json={
            "model": "sam-segment",
            "inputs": [
                {
                    "media_uri": "k",
                    "modality": "image",
                    "extra": {"image_b64": b64},
                }
            ],
        },
    )
    assert resp.status_code == 200
    anns = resp.json()["annotations"]
    assert len(anns) == 1
    assert anns[0]["ann_type"] == "polygon"
    assert len(anns[0]["payload"]["points"]) >= 3


def test_sam_missing_b64() -> None:
    resp = client.post(
        "/v1/infer",
        json={
            "model": "sam-segment",
            "inputs": [{"media_uri": "k", "modality": "image"}],
        },
    )
    assert resp.status_code == 400


def test_llm_preference_stub_infer() -> None:
    resp = client.post(
        "/v1/infer",
        json={
            "model": "llm-preference",
            "inputs": [{"media_uri": "k", "modality": "image"}],
        },
    )
    assert resp.status_code == 200
    anns = resp.json()["annotations"]
    assert len(anns) == 1
    assert anns[0]["ann_type"] == "preference_pair"
    assert anns[0]["payload"]["a_ref"]
    assert anns[0]["payload"]["b_ref"]
    assert anns[0]["payload"]["chosen"] in {"a", "b", "tie"}


def test_unknown_model() -> None:
    resp = client.post(
        "/v1/infer",
        json={"model": "nope", "inputs": [{"modality": "image"}]},
    )
    assert resp.status_code == 404

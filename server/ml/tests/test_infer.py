from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_and_models() -> None:
    assert client.get("/health").json() == {"status": "ok"}
    models = client.get("/v1/models").json()["models"]
    assert any(m["name"] == "mock-detect" for m in models)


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


def test_unknown_model() -> None:
    resp = client.post(
        "/v1/infer",
        json={"model": "nope", "inputs": [{"modality": "image"}]},
    )
    assert resp.status_code == 404

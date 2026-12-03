import json
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
OPENAPI_DIR = REPO_ROOT / "docs" / "02-需求与设计" / "openapi"


def test_api_openapi_snapshot_has_health_and_v1() -> None:
    path = OPENAPI_DIR / "annoforge-api.v1.json"
    assert path.is_file(), f"missing {path}"
    data = json.loads(path.read_text(encoding="utf-8"))
    paths = data.get("paths") or {}
    assert "/health" in paths
    assert any(p.startswith("/api/v1/") for p in paths), paths.keys()


def test_ml_openapi_snapshot_has_health_and_infer() -> None:
    path = OPENAPI_DIR / "annoforge-ml.v1.json"
    assert path.is_file(), f"missing {path}"
    data = json.loads(path.read_text(encoding="utf-8"))
    paths = data.get("paths") or {}
    assert "/health" in paths
    assert "/v1/infer" in paths


def test_export_openapi_script_exists() -> None:
    script = REPO_ROOT / "server" / "api" / "scripts" / "export_openapi.py"
    assert script.is_file()

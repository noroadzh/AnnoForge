#!/usr/bin/env python3
"""Export FastAPI OpenAPI JSON for main API and ML into docs/."""

from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[3]
OUT_DIR = REPO_ROOT / "docs" / "02-需求与设计" / "openapi"


def _write(name: str, schema: dict) -> Path:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUT_DIR / name
    path.write_text(json.dumps(schema, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def export_api() -> Path:
    api_root = REPO_ROOT / "server" / "api"
    sys.path.insert(0, str(api_root))
    from app.main import create_app  # noqa: WPS433

    app = create_app()
    return _write("annoforge-api.v1.json", app.openapi())


def export_ml() -> Path:
    ml_root = REPO_ROOT / "server" / "ml"
    # Prefer ML package over api when importing app.main
    while str(REPO_ROOT / "server" / "api") in sys.path:
        sys.path.remove(str(REPO_ROOT / "server" / "api"))
    for key in list(sys.modules):
        if key == "app" or key.startswith("app."):
            del sys.modules[key]
    sys.path.insert(0, str(ml_root))
    from app.main import create_app  # noqa: WPS433

    app = create_app()
    return _write("annoforge-ml.v1.json", app.openapi())


def main() -> None:
    api_path = export_api()
    ml_path = export_ml()
    print(api_path)
    print(ml_path)


if __name__ == "__main__":
    main()

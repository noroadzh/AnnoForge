from pathlib import Path


def test_prometheus_config_scrapes_api_metrics() -> None:
    root = Path(__file__).resolve().parents[4]
    cfg = (root / "deploy" / "observability" / "prometheus.yml").read_text()
    assert "api:8000" in cfg
    assert "metrics_path: /metrics" in cfg
    assert "annoforge-api" in cfg

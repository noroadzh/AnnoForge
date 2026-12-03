from pathlib import Path

OBS = Path(__file__).resolve().parents[4] / "deploy" / "observability"


def test_prometheus_config_scrapes_api_metrics() -> None:
    cfg = (OBS / "prometheus.yml").read_text()
    assert "api:8000" in cfg
    assert "metrics_path: /metrics" in cfg
    assert "annoforge-api" in cfg


def test_prometheus_config_loads_alert_rules() -> None:
    cfg = (OBS / "prometheus.yml").read_text()
    assert "rule_files" in cfg
    assert "alerts.yml" in cfg
    alerts = (OBS / "alerts.yml").read_text()
    assert "AnnoForgeApiDown" in alerts
    assert "AnnoForgePrelabelFailed" in alerts


def test_obs_compose_mounts_alerts() -> None:
    root = Path(__file__).resolve().parents[4]
    compose = (root / "docker-compose.obs.yml").read_text()
    assert "alerts.yml" in compose


def test_prometheus_sends_alerts_to_alertmanager() -> None:
    cfg = (OBS / "prometheus.yml").read_text()
    assert "alerting:" in cfg
    assert "alertmanagers:" in cfg
    assert "alertmanager:9093" in cfg


def test_obs_compose_defines_alertmanager() -> None:
    root = Path(__file__).resolve().parents[4]
    compose = (root / "docker-compose.obs.yml").read_text()
    assert "alertmanager:" in compose
    assert "9093:9093" in compose
    assert "alertmanager.yml" in compose
    am = (OBS / "alertmanager.yml").read_text()
    assert "receivers:" in am
    assert "route:" in am

from app.api.routes.metrics import render_metrics


def test_render_metrics_includes_up_and_gauges() -> None:
    body = render_metrics({"queued": 2, "succeeded": 1})
    assert "annoforge_up 1" in body
    assert 'annoforge_prelabel_jobs{status="queued"} 2' in body
    assert 'annoforge_prelabel_jobs{status="succeeded"} 1' in body


def test_render_metrics_without_counts_still_has_up() -> None:
    body = render_metrics(None)
    assert "annoforge_up 1" in body
    assert "annoforge_prelabel_jobs{" not in body

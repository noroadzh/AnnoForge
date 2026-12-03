import logging

from app.core.settings import Settings
from app.services.email_service import EmailService


def test_console_sink_logs(caplog) -> None:
    settings = Settings(email_sink="console", smtp_host="")
    with caplog.at_level(logging.INFO, logger="annoforge.email"):
        EmailService(settings).send(to="a@example.com", subject="hi", body="body")
    assert "a@example.com" in caplog.text
    assert "hi" in caplog.text

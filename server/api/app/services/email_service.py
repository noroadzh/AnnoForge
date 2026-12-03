"""Outbound email with console sink (dev) or SMTP."""

from __future__ import annotations

import logging
import smtplib
from email.message import EmailMessage

from app.core.settings import Settings, get_settings

logger = logging.getLogger("annoforge.email")


class EmailService:
    def __init__(self, settings: Settings | None = None) -> None:
        self.settings = settings or get_settings()

    def send(self, *, to: str, subject: str, body: str) -> None:
        if not to:
            return
        sink = (self.settings.email_sink or "console").lower()
        if sink == "console" or not self.settings.smtp_host:
            logger.info("EMAIL to=%s subject=%s\n%s", to, subject, body)
            return
        msg = EmailMessage()
        msg["From"] = self.settings.smtp_from or "noreply@annoforge.local"
        msg["To"] = to
        msg["Subject"] = subject
        msg.set_content(body)
        with smtplib.SMTP(self.settings.smtp_host, self.settings.smtp_port) as smtp:
            if self.settings.smtp_use_tls:
                smtp.starttls()
            if self.settings.smtp_user:
                smtp.login(self.settings.smtp_user, self.settings.smtp_password)
            smtp.send_message(msg)

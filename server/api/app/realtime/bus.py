"""Cross-process realtime bridge via Redis pub/sub.

Producers call :func:`emit_project_event`. When Redis publish succeeds, the API
subscriber fans out to local WebSocket clients. When Redis is unavailable
(tests / eager single-process), fall back to in-process :mod:`hub`.
"""

from __future__ import annotations

import asyncio
import json
import logging
from typing import Any
from uuid import UUID

from app.core.settings import get_settings
from app.realtime.hub import hub

logger = logging.getLogger(__name__)

CHANNEL = "annoforge:realtime:events"


async def emit_project_event(project_id: UUID, event: dict[str, Any]) -> None:
    """Publish a project-scoped event; fall back to local hub if Redis fails."""
    payload = json.dumps({"project_id": str(project_id), "event": event})
    if await _try_publish(payload):
        return
    await hub.broadcast(project_id, event)


async def _try_publish(payload: str) -> bool:
    try:
        import redis.asyncio as redis

        client = redis.from_url(
            get_settings().redis_url,
            decode_responses=True,
            socket_connect_timeout=0.5,
            socket_timeout=0.5,
        )
        try:
            await client.publish(CHANNEL, payload)
            return True
        finally:
            await client.aclose()
    except Exception:  # noqa: BLE001 — fallback to local hub
        logger.debug("realtime redis publish failed; using local hub", exc_info=True)
        return False


async def handle_bus_message(raw: str) -> None:
    """Forward one bus payload into the local hub (used by subscriber + tests)."""
    try:
        data = json.loads(raw)
        project_id = UUID(str(data["project_id"]))
        event = data["event"]
        if not isinstance(event, dict):
            return
    except (TypeError, ValueError, KeyError, json.JSONDecodeError):
        logger.warning("invalid realtime bus payload")
        return
    await hub.broadcast(project_id, event)


async def subscribe_realtime(stop: asyncio.Event) -> None:
    """Block until *stop* is set, forwarding Redis messages to the local hub."""
    try:
        import redis.asyncio as redis

        client = redis.from_url(
            get_settings().redis_url,
            decode_responses=True,
            socket_connect_timeout=0.5,
            socket_timeout=1.0,
        )
    except Exception:  # noqa: BLE001
        logger.warning("realtime subscriber could not connect; local-only mode")
        await stop.wait()
        return

    pubsub = client.pubsub()
    try:
        await pubsub.subscribe(CHANNEL)
        while not stop.is_set():
            try:
                message = await pubsub.get_message(
                    ignore_subscribe_messages=True, timeout=1.0
                )
            except Exception:  # noqa: BLE001 — redis blip; keep trying until stop
                if stop.is_set():
                    break
                await asyncio.sleep(0.5)
                continue
            if message is None:
                await asyncio.sleep(0.05)
                continue
            data = message.get("data")
            if isinstance(data, str):
                await handle_bus_message(data)
    except asyncio.CancelledError:
        raise
    except Exception:  # noqa: BLE001
        logger.exception("realtime subscriber stopped with error")
    finally:
        try:
            await pubsub.unsubscribe(CHANNEL)
            await pubsub.aclose()
        except Exception:  # noqa: BLE001
            pass
        try:
            await client.aclose()
        except Exception:  # noqa: BLE001
            pass

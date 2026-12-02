import json
from unittest.mock import AsyncMock, MagicMock, patch
from uuid import uuid4

import pytest

from app.realtime import bus
from app.realtime.hub import hub


@pytest.mark.asyncio
async def test_emit_falls_back_to_hub_when_redis_unavailable() -> None:
    project_id = uuid4()
    ws = MagicMock()
    ws.send_text = AsyncMock()
    await hub.connect(project_id, ws)

    with patch.object(bus, "_try_publish", new=AsyncMock(return_value=False)):
        await bus.emit_project_event(project_id, {"type": "prelabel.done", "status": "failed"})

    ws.send_text.assert_awaited()
    payload = json.loads(ws.send_text.await_args.args[0])
    assert payload["type"] == "prelabel.done"
    await hub.disconnect(project_id, ws)


@pytest.mark.asyncio
async def test_emit_skips_local_hub_when_redis_publishes() -> None:
    project_id = uuid4()
    ws = MagicMock()
    ws.send_text = AsyncMock()
    await hub.connect(project_id, ws)

    with patch.object(bus, "_try_publish", new=AsyncMock(return_value=True)):
        await bus.emit_project_event(project_id, {"type": "prelabel.progress", "progress": 50})

    ws.send_text.assert_not_awaited()
    await hub.disconnect(project_id, ws)


@pytest.mark.asyncio
async def test_handle_bus_message_forwards_to_hub() -> None:
    project_id = uuid4()
    ws = MagicMock()
    ws.send_text = AsyncMock()
    await hub.connect(project_id, ws)

    raw = json.dumps(
        {
            "project_id": str(project_id),
            "event": {"type": "prelabel.progress", "progress": 10},
        }
    )
    await bus.handle_bus_message(raw)

    ws.send_text.assert_awaited()
    payload = json.loads(ws.send_text.await_args.args[0])
    assert payload["progress"] == 10
    await hub.disconnect(project_id, ws)


@pytest.mark.asyncio
async def test_handle_bus_message_ignores_invalid() -> None:
    await bus.handle_bus_message("not-json")
    await bus.handle_bus_message(json.dumps({"project_id": "nope"}))

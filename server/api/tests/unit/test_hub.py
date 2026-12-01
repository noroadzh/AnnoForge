import pytest
from unittest.mock import AsyncMock

from app.realtime.hub import ProjectHub
from uuid import uuid4


@pytest.mark.asyncio
async def test_hub_broadcast_skips_dead_sockets() -> None:
    hub = ProjectHub()
    project_id = uuid4()
    good = AsyncMock()
    bad = AsyncMock()
    bad.send_text.side_effect = RuntimeError("gone")
    await hub.connect(project_id, good)
    await hub.connect(project_id, bad)
    await hub.broadcast(project_id, {"type": "ping"})
    good.send_text.assert_awaited()
    # dead socket removed
    assert bad not in hub._rooms.get(str(project_id), set())

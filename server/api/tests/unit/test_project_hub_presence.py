import pytest
from uuid import uuid4

from app.realtime.hub import ProjectHub


class FakeWS:
    def __init__(self) -> None:
        self.sent: list[str] = []

    async def send_text(self, payload: str) -> None:
        self.sent.append(payload)


@pytest.mark.asyncio
async def test_presence_members_dedupes_by_user() -> None:
    hub = ProjectHub()
    pid = uuid4()
    uid = uuid4()
    a = FakeWS()
    b = FakeWS()
    await hub.connect(pid, a, {"user_id": str(uid), "email": "a@ex.com"})  # type: ignore[arg-type]
    await hub.connect(pid, b, {"user_id": str(uid), "email": "a@ex.com"})  # type: ignore[arg-type]
    members = hub.presence_members(pid)
    assert len(members) == 1
    assert members[0]["email"] == "a@ex.com"


@pytest.mark.asyncio
async def test_disconnect_removes_user_when_last_socket() -> None:
    hub = ProjectHub()
    pid = uuid4()
    uid = uuid4()
    ws = FakeWS()
    await hub.connect(pid, ws, {"user_id": str(uid), "email": "b@ex.com"})  # type: ignore[arg-type]
    await hub.disconnect(pid, ws)  # type: ignore[arg-type]
    assert hub.presence_members(pid) == []

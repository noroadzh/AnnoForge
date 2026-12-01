import asyncio
import json
from collections import defaultdict
from uuid import UUID

from fastapi import WebSocket


class ProjectHub:
    def __init__(self) -> None:
        self._rooms: dict[str, set[WebSocket]] = defaultdict(set)
        self._lock = asyncio.Lock()

    async def connect(self, project_id: UUID, ws: WebSocket) -> None:
        async with self._lock:
            self._rooms[str(project_id)].add(ws)

    async def disconnect(self, project_id: UUID, ws: WebSocket) -> None:
        async with self._lock:
            room = self._rooms.get(str(project_id))
            if not room:
                return
            room.discard(ws)
            if not room:
                self._rooms.pop(str(project_id), None)

    async def broadcast(self, project_id: UUID, event: dict) -> None:
        payload = json.dumps(event)
        async with self._lock:
            sockets = list(self._rooms.get(str(project_id), set()))
        stale: list[WebSocket] = []
        for ws in sockets:
            try:
                await ws.send_text(payload)
            except Exception:  # noqa: BLE001
                stale.append(ws)
        for ws in stale:
            await self.disconnect(project_id, ws)


hub = ProjectHub()

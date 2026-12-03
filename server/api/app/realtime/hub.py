import asyncio
import json
from collections import defaultdict
from typing import Any
from uuid import UUID

from fastapi import WebSocket


class ProjectHub:
    def __init__(self) -> None:
        # project_id -> { websocket -> member meta }
        self._rooms: dict[str, dict[WebSocket, dict[str, Any]]] = defaultdict(dict)
        self._lock = asyncio.Lock()

    async def connect(
        self,
        project_id: UUID,
        ws: WebSocket,
        member: dict[str, Any] | None = None,
    ) -> None:
        meta = dict(member or {})
        async with self._lock:
            self._rooms[str(project_id)][ws] = meta

    async def disconnect(self, project_id: UUID, ws: WebSocket) -> None:
        async with self._lock:
            room = self._rooms.get(str(project_id))
            if not room:
                return
            room.pop(ws, None)
            if not room:
                self._rooms.pop(str(project_id), None)

    def presence_members(self, project_id: UUID) -> list[dict[str, Any]]:
        room = self._rooms.get(str(project_id), {})
        by_id: dict[str, dict[str, Any]] = {}
        for meta in room.values():
            uid = meta.get("user_id")
            if not uid:
                continue
            key = str(uid)
            by_id[key] = {
                "user_id": key,
                "email": meta.get("email"),
            }
        return list(by_id.values())

    async def broadcast_presence(self, project_id: UUID) -> None:
        await self.broadcast(
            project_id,
            {
                "type": "presence.update",
                "project_id": str(project_id),
                "users": self.presence_members(project_id),
            },
        )

    async def broadcast(self, project_id: UUID, event: dict) -> None:
        payload = json.dumps(event)
        async with self._lock:
            sockets = list(self._rooms.get(str(project_id), {}).keys())
        stale: list[WebSocket] = []
        for ws in sockets:
            try:
                await ws.send_text(payload)
            except Exception:  # noqa: BLE001
                stale.append(ws)
        for ws in stale:
            await self.disconnect(project_id, ws)


hub = ProjectHub()

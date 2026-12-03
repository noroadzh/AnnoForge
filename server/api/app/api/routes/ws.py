import json
from uuid import UUID

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

from app.core.errors import AppError
from app.core.security import decode_access_token
from app.core.settings import get_settings
from app.db.session import get_session_factory
from app.realtime.hub import hub
from app.repositories.user_repo import UserRepository
from app.services.project_service import ProjectService

router = APIRouter(tags=["ws"])


@router.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket, token: str | None = None) -> None:
    if not token:
        await websocket.close(code=4401)
        return
    settings = get_settings()
    try:
        user_id = decode_access_token(token, settings)
    except Exception:  # noqa: BLE001
        await websocket.close(code=4401)
        return

    await websocket.accept()
    factory = get_session_factory()
    subscribed: UUID | None = None
    try:
        while True:
            raw = await websocket.receive_text()
            try:
                msg = json.loads(raw)
            except json.JSONDecodeError:
                await websocket.send_text(json.dumps({"error": "invalid_json"}))
                continue
            if msg.get("action") != "subscribe":
                await websocket.send_text(json.dumps({"error": "unknown_action"}))
                continue
            project_id = UUID(str(msg["project_id"]))
            try:
                async with factory() as db:
                    user = await UserRepository(db).get_by_id(user_id)
                    if user is None:
                        await websocket.close(code=4401)
                        return
                    await ProjectService(db).get_accessible(user, project_id)
            except AppError as exc:
                await websocket.send_text(
                    json.dumps({"error": exc.code, "message": exc.message})
                )
                continue
            if subscribed is not None:
                await hub.disconnect(subscribed, websocket)
                await hub.broadcast_presence(subscribed)
            subscribed = project_id
            await hub.connect(
                project_id,
                websocket,
                {
                    "user_id": str(user.id),
                    "email": user.email,
                },
            )
            await websocket.send_text(
                json.dumps({"ok": True, "subscribed": str(project_id)})
            )
            await hub.broadcast_presence(project_id)
    except WebSocketDisconnect:
        if subscribed is not None:
            await hub.disconnect(subscribed, websocket)
            await hub.broadcast_presence(subscribed)

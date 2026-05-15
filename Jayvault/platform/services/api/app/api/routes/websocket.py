from __future__ import annotations

from fastapi import APIRouter, WebSocket, WebSocketDisconnect

router = APIRouter()


@router.websocket("/ws/intelligence")
async def intelligence_socket(websocket: WebSocket) -> None:
    await websocket.accept()
    try:
        await websocket.send_json({"type": "connected", "payload": {"stream": "intelligence"}})
        while True:
            message = await websocket.receive_text()
            await websocket.send_json({"type": "echo", "payload": {"message": message}})
    except WebSocketDisconnect:
        return


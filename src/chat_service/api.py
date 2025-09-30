from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from typing import Dict, Set

app = FastAPI(title="Chat Service (demo)")
rooms: Dict[str, Set[WebSocket]] = {}

@app.websocket("/ws/{room}")
async def ws_room(ws: WebSocket, room: str):
    await ws.accept()
    rooms.setdefault(room, set()).add(ws)
    try:
        while True:
            msg = await ws.receive_text()
            for peer in list(rooms[room]):
                await peer.send_text(f"{room}: {msg}")
    except WebSocketDisconnect:
        rooms[room].discard(ws)
        if not rooms[room]:
            rooms.pop(room, None)

@app.get("/")
def root():
    return {"status": "ok", "service": "chat-service"}

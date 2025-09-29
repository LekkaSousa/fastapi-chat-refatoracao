from typing import Dict, Set
from fastapi import WebSocket


class WebSocketManager:

    def __init__(self):

        self.rooms: Dict[str, Set[WebSocket]] = {}

    async def connect(self, room: str, websocket: WebSocket):
        await websocket.accept()
        self.rooms.setdefault(room, set()).add(websocket)

    def disconnect(self, room: str, websocket: WebSocket):
        connections = self.rooms.get(room)
        if connections and websocket in connections:
            connections.remove(websocket)
            if not connections:
                self.rooms.pop(room, None)

    async def broadcast(self, room: str, payload: dict):
        connections = list(self.rooms.get(room, []))
        for websocket in connections:
            try:
                await websocket.send_json(payload)
            except Exception:
                self.disconnect(room, websocket)


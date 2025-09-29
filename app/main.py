from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timezone
from pydantic import ValidationError

from app.config import (
    APP_TITLE, 
    CORS_ORIGINS, 
    CORS_CREDENTIALS, 
    CORS_METHODS, 
    CORS_HEADERS,
    MAX_USERNAME_LENGTH,
    MAX_CONTENT_LENGTH
)
from app.database import get_database, serialize_document
from app.ws_manager import WebSocketManager
from app.routes.messages import router as messages_router
from app.models import WebSocketMessage

app = FastAPI(title=APP_TITLE)


app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=CORS_CREDENTIALS,
    allow_methods=CORS_METHODS,
    allow_headers=CORS_HEADERS,
)


websocket_manager = WebSocketManager()


app.include_router(messages_router)


app.mount("/static", StaticFiles(directory="app/static"), name="static")


@app.get("/", include_in_schema=False)
async def index():

    return FileResponse("app/static/index.html")


@app.websocket("/ws/{room}")
async def websocket_endpoint(websocket: WebSocket, room: str):

    await websocket_manager.connect(room, websocket)
    
    try:

        db = get_database()
        cursor = db["messages"].find({"room": room}).sort("_id", -1).limit(20)
        items = [serialize_document(d) async for d in cursor]
        items.reverse()
        await websocket.send_json({"type": "history", "items": items})


        while True:
            payload = await websocket.receive_json()
            
            try:

                ws_message = WebSocketMessage(**payload)
                

                doc = {
                    "room": room,
                    "username": ws_message.username[:MAX_USERNAME_LENGTH],
                    "content": ws_message.content[:MAX_CONTENT_LENGTH],
                    "created_at": datetime.now(timezone.utc),
                }
                

                result = await db["messages"].insert_one(doc)
                doc["_id"] = result.inserted_id
                

                await websocket_manager.broadcast(
                    room, 
                    {"type": "message", "item": serialize_document(doc)}
                )
                
            except ValidationError:

                continue
            
    except WebSocketDisconnect:
        websocket_manager.disconnect(room, websocket)


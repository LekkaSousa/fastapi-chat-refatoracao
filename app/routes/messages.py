from fastapi import APIRouter, Query, HTTPException
from bson import ObjectId
from datetime import datetime, timezone
from typing import Optional

from app.database import get_database, serialize_document
from app.config import DEFAULT_MESSAGE_LIMIT, MAX_MESSAGE_LIMIT
from app.models import MessageIn, MessageOut, MessagesResponse

router = APIRouter()


@router.get("/rooms/{room}/messages", response_model=MessagesResponse)
async def get_messages(
    room: str, 
    limit: int = Query(DEFAULT_MESSAGE_LIMIT, ge=1, le=MAX_MESSAGE_LIMIT), 
    before_id: Optional[str] = Query(None)
):
    query = {"room": room}
    
    if before_id:
        try:
            query["_id"] = {"$lt": ObjectId(before_id)}
        except Exception:
            raise HTTPException(
                status_code=400, 
                detail="ID de mensagem inválido para paginação"
            )

    db = get_database()
    cursor = db["messages"].find(query).sort("_id", -1).limit(limit)
    docs = [serialize_document(d) async for d in cursor]
    docs.reverse()
    
    next_cursor = docs[0]["_id"] if docs else None
    return MessagesResponse(items=docs, next_cursor=next_cursor)


@router.post("/rooms/{room}/messages", status_code=201, response_model=MessageOut)
async def post_message(room: str, message: MessageIn):

    doc = {
        "room": room,
        "username": message.username,
        "content": message.content,
        "created_at": datetime.now(timezone.utc),
    }
    
    db = get_database()
    result = await db["messages"].insert_one(doc)
    doc["_id"] = result.inserted_id
    
    return MessageOut(**serialize_document(doc))


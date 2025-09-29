from pydantic import BaseModel, Field, validator
from datetime import datetime
from typing import Optional


class MessageIn(BaseModel):

    username: str = Field(..., min_length=1, max_length=50, description="Nome do usuário")
    content: str = Field(..., min_length=1, max_length=1000, description="Conteúdo da mensagem")
    
    @validator('username')
    def username_must_not_be_empty(cls, v):

        if not v.strip():
            raise ValueError('Nome de usuário não pode estar vazio')
        return v.strip()
    
    @validator('content')
    def content_must_not_be_empty(cls, v):

        if not v.strip():
            raise ValueError('Conteúdo da mensagem não pode estar vazio')
        return v.strip()


class MessageOut(BaseModel):

    id: str = Field(..., description="ID único da mensagem", alias="_id")
    room: str = Field(..., description="Nome da sala")
    username: str = Field(..., description="Nome do usuário")
    content: str = Field(..., description="Conteúdo da mensagem")
    created_at: str = Field(..., description="Data e hora de criação em formato ISO")
    
    class Config:
        populate_by_name = True


class MessagesResponse(BaseModel):

    items: list[MessageOut] = Field(..., description="Lista de mensagens")
    next_cursor: Optional[str] = Field(None, description="Cursor para próxima página")


class WebSocketMessage(BaseModel):

    username: Optional[str] = Field("anon", description="Nome do usuário")
    content: str = Field(..., min_length=1, description="Conteúdo da mensagem")
    
    @validator('content')
    def content_must_not_be_empty(cls, v):
   
        if not v.strip():
            raise ValueError('Conteúdo da mensagem não pode estar vazio')
        return v.strip()


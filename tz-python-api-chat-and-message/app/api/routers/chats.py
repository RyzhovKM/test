from fastapi import APIRouter, Depends, Query
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.schemas.chat import ChatCreate, ChatResponse
from app.schemas.message import MessageCreate, MessageResponse
from app.services import chats
from app.core.config import config
print(config.database_url)


router = APIRouter(prefix="/chats", tags=["Chats"])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=ChatResponse)
def create_chat(data: ChatCreate, db: Session = Depends(get_db)):
    return chats.create_chat(db, data)

@router.post("/{chat_id}/messages/", response_model=MessageResponse)
def create_message(chat_id: int, data: MessageCreate, db: Session = Depends(get_db)):
    return chats.create_message(db, chat_id, data)

@router.get("/{chat_id}")
def get_chat(chat_id: int, limit: int = Query(20, le=100), db: Session = Depends(get_db)):
    chat, messages = chats.get_chat_and_messages(db, chat_id, limit)
    return {
        "chat": ChatResponse.model_validate(chat),
        "messages": [MessageResponse.model_validate(m) for m in messages],
    }

@router.delete("/{chat_id}", status_code=204)
def delete_chat(chat_id: int, db: Session = Depends(get_db)):
    chats.delete_chat(db, chat_id)
from fastapi import FastAPI
from app.api.routers.chats import router
from app.models import Chat, Message
 

app = FastAPI(title="Chat API")
app.include_router(router)
 

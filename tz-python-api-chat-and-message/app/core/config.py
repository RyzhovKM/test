from pydantic import BaseModel

class Config(BaseModel):
    database_url: str = "postgresql+psycopg2://postgres:postgres@db:5432/chats"

config = Config()
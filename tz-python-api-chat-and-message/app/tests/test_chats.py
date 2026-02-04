from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_create_chat():
    r = client.post("/chats/", json={"title": "Test Chat"})
    assert r.status_code == 200
    assert r.json()["title"] == "Test Chat"

# Tests for the FastAPI app in main.py
from fastapi.testclient import TestClient

import main
from main import app

# Client that sends requests to the app without starting a server
client = TestClient(app)


# GET /health should return 200 and {"status": "ok"}
def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


# POST /chat should return the model's reply (Ollama is faked, no real call)
def test_chat(monkeypatch):
    # Fake ollama.chat that returns a fixed reply
    def fake_chat(**kwargs):
        return {"message": {"content": "fake reply"}}

    monkeypatch.setattr(main.ollama, "chat", fake_chat)
    response = client.post("/chat", json={"message": "hi"})
    assert response.status_code == 200
    assert response.json() == {"reply": "fake reply"}


# POST /chat without "message" should fail validation with 422
def test_chat_missing_message():
    response = client.post("/chat", json={})
    assert response.status_code == 422

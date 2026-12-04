# Tests for the FastAPI app in main.py
from types import SimpleNamespace

from fastapi.testclient import TestClient

import main
from main import app

# Client that sends requests to the app without starting a server
client = TestClient(app)


# GET / should return an HTML page with the "MES Assistant" heading
def test_home_page():
    response = client.get("/")
    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]
    assert "MES Assistant" in response.text
    assert 'id="question"' in response.text
    assert 'id="send"' in response.text
    assert 'id="reply"' in response.text
    assert '<script>' in response.text
    assert '"/chat"' in response.text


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
    assert response.json()["reply"] == "fake reply"
    assert response.json()["tools_used"] == []


# POST /chat without "message" should fail validation with 422
def test_chat_missing_message():
    response = client.post("/chat", json={})
    assert response.status_code == 422


# POST /chat where the model asks for a tool: the tool runs, then the model answers
def test_chat_with_tool_call(monkeypatch):
    # Every call to the fake ollama.chat is recorded here
    calls = []

    # First call (with tools) asks for get_open_incidents; second call returns the answer
    def fake_chat(**kwargs):
        calls.append(kwargs)
        if "tools" in kwargs:
            call = SimpleNamespace(
                function=SimpleNamespace(name="get_open_incidents", arguments={})
            )
            return {"message": {"tool_calls": [call]}}
        return {"message": {"content": "CNC-02 and WELD-01 are open"}}

    monkeypatch.setattr(main.ollama, "chat", fake_chat)
    response = client.post("/chat", json={"message": "Which incidents are open?"})
    assert response.status_code == 200
    assert response.json()["reply"] == "CNC-02 and WELD-01 are open"
    assert response.json()["tools_used"] == ["get_open_incidents"]
    assert len(calls) == 2
    assert calls[1]["messages"][-1]["role"] == "tool"

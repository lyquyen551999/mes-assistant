# Tests for the FastAPI app in main.py
from fastapi.testclient import TestClient

from main import app

# Client that sends requests to the app without starting a server
client = TestClient(app)


# GET /health should return 200 and {"status": "ok"}
def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

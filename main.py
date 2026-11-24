# Minimal FastAPI app with a health check and a chat endpoint
import ollama
from fastapi import FastAPI
from pydantic import BaseModel

# Create the application instance
app = FastAPI()


# Request body for /chat: {"message": "<text>"}
class ChatRequest(BaseModel):
    message: str


# Health check: lets clients verify the service is running
@app.get("/health")
def health():
    return {"status": "ok"}


# Chat: send the user's message to local llama3.2 and return its reply
@app.post("/chat")
def chat(req: ChatRequest):
    response = ollama.chat(
        model="llama3.2",
        messages=[{"role": "user", "content": req.message}],
    )
    return {"reply": response["message"]["content"]}

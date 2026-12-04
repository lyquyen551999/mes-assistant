# Minimal FastAPI app with a health check and a chat endpoint
import ollama
from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from pydantic import BaseModel

from mes_tools import AVAILABLE, TOOLS

# Create the application instance
app = FastAPI()


# Request body for /chat: {"message": "<text>"}
class ChatRequest(BaseModel):
    message: str


# Home page: a minimal HTML page with the app's heading
@app.get("/", response_class=HTMLResponse)
def home():
    return (
        "<!DOCTYPE html><html><body><h1>MES Assistant</h1>"
        '<input type="text" id="question">'
        '<button id="send">Send</button>'
        '<div id="reply"></div>'
        "</body></html>"
    )


# Health check: lets clients verify the service is running
@app.get("/health")
def health():
    return {"status": "ok"}


MODEL = "qwen2.5:3b"


# Chat: send the user's message to the local model set in MODEL and return its reply
@app.post("/chat")
def chat(req: ChatRequest):
    messages = [{"role": "user", "content": req.message}]
    response = ollama.chat(model=MODEL, messages=messages, tools=TOOLS, options={"temperature": 0})

    # If the model asked for tools, run them and send the results back
    tool_calls = response["message"].get("tool_calls")
    tools_used = []
    if tool_calls:
        messages.append(response["message"])
        for call in tool_calls:
            tools_used.append(call.function.name)
            func = AVAILABLE[call.function.name]
            result = func(**call.function.arguments)
            messages.append(
                {"role": "tool", "tool_name": call.function.name, "content": str(result)}
            )
        response = ollama.chat(model=MODEL, messages=messages, options={"temperature": 0})

    return {"reply": response["message"]["content"], "tools_used": tools_used}

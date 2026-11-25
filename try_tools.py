import ollama

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_open_incidents",
            "description": "List incidents that are not resolved yet (status open or in_progress).",
            "parameters": {"type": "object", "properties": {}},
        },
    }
]

response = ollama.chat(
    model="llama3.2",
    messages=[{"role": "user", "content": "Which machines have unresolved incidents right now?"}],
    tools=TOOLS,
)
print(response["message"])

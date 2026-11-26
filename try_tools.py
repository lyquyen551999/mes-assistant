import ollama
from mes_tools import get_open_incidents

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

messages = [{"role": "user", "content": "Which machines have unresolved incidents right now?"}]

response = ollama.chat(
    model="llama3.2",
    messages=messages,
    tools=TOOLS,
)
messages.append(response["message"])
print(response["message"])

AVAILABLE = {"get_open_incidents": get_open_incidents}

for call in response["message"].tool_calls or []:
    func = AVAILABLE[call.function.name]
    result = func(**call.function.arguments)
    print(call.function.name, "->", result)
    messages.append({"role": "tool", "tool_name": call.function.name, "content": str(result)})

if response["message"].tool_calls:
    final = ollama.chat(model="llama3.2", messages=messages)
    print(final["message"].content)

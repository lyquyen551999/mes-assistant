import ollama
from mes_tools import AVAILABLE, TOOLS

messages = [{"role": "user", "content": "Which machines have unresolved incidents right now?"}]

response = ollama.chat(
    model="qwen2.5:3b",
    messages=messages,
    tools=TOOLS,
)
messages.append(response["message"])
print(response["message"])

for call in response["message"].tool_calls or []:
    func = AVAILABLE[call.function.name]
    result = func(**call.function.arguments)
    print(call.function.name, "->", result)
    messages.append({"role": "tool", "tool_name": call.function.name, "content": str(result)})

if response["message"].tool_calls:
    final = ollama.chat(model="qwen2.5:3b", messages=messages)
    print(final["message"].content)

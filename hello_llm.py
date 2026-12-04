# Minimal example: ask a local Ollama model one question
import ollama

# Send a single user message to the local model
response = ollama.chat(
    model="qwen2.5:3b",
    messages=[
        {
            "role": "user",
            "content": "In one sentence, what is a Manufacturing Execution System (MES)?",
        }
    ],
)

# Print the model's reply text
print(response["message"]["content"])

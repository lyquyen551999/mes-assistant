# Minimal example: ask a local Ollama model one question
import ollama

# Send a single user message to the llama3.2 model
response = ollama.chat(
    model="llama3.2",
    messages=[
        {
            "role": "user",
            "content": "In one sentence, what is a Manufacturing Execution System (MES)?",
        }
    ],
)

# Print the model's reply text
print(response["message"]["content"])

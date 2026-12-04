import math
import ollama


def load_chunks(path="sop.md"):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    chunks = []
    for line in text.splitlines():
        if line.startswith("## "):
            chunks.append(line)
        elif chunks:
            chunks[-1] = chunks[-1] + "\n" + line
    return [chunk.strip() for chunk in chunks]


def embed_text(text):
    response = ollama.embed(model="nomic-embed-text", input=text)
    return response["embeddings"][0]


def cosine_similarity(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = math.sqrt(sum(x * x for x in a))
    norm_b = math.sqrt(sum(y * y for y in b))
    return dot / (norm_a * norm_b)


def search(question, chunks, top_k=2):
    question_vector = embed_text(question)
    scored = []
    for chunk in chunks:
        score = cosine_similarity(question_vector, embed_text(chunk))
        scored.append((score, chunk))
    scored.sort(reverse=True)
    return [chunk for score, chunk in scored[:top_k]]

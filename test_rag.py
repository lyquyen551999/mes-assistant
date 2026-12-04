import rag
from rag import load_chunks


def test_load_chunks_count():
    assert len(load_chunks()) == 6


def test_each_chunk_starts_with_heading():
    assert all(chunk.startswith("## ") for chunk in load_chunks())


def test_first_chunk_is_section_one():
    assert load_chunks()[0].startswith("## 1.")


def test_embed_text_returns_first_vector(monkeypatch):
    calls = []

    def fake_embed(**kwargs):
        calls.append(kwargs)
        return {"embeddings": [[0.1, 0.2, 0.3]]}

    monkeypatch.setattr(rag.ollama, "embed", fake_embed)
    assert rag.embed_text("hello") == [0.1, 0.2, 0.3]
    assert calls[0]["input"] == "hello"


def test_cosine_same_direction():
    assert rag.cosine_similarity([1, 0], [2, 0]) == 1.0


def test_cosine_perpendicular():
    assert rag.cosine_similarity([1, 0], [0, 1]) == 0.0


def test_cosine_opposite_direction():
    assert rag.cosine_similarity([1, 0], [-1, 0]) == -1.0


def test_search_returns_most_similar_chunk(monkeypatch):
    def fake_embed_text(text):
        return [1, 0] if "spindle" in text.lower() else [0, 1]

    monkeypatch.setattr(rag, "embed_text", fake_embed_text)
    chunks = ["## 1. Spindle overheating", "## 2. Oil leak"]
    result = rag.search("My spindle is hot", chunks, top_k=1)
    assert result == ["## 1. Spindle overheating"]


def test_ask_sop_puts_best_chunks_in_prompt(monkeypatch):
    calls = []

    def fake_search(question, chunks, top_k=2):
        return ["## 1. Spindle overheating", "## 2. Oil leak"]

    def fake_chat(**kwargs):
        calls.append(kwargs)
        return {"message": {"content": "fake answer"}}

    monkeypatch.setattr(rag, "search", fake_search)
    monkeypatch.setattr(rag.ollama, "chat", fake_chat)
    assert rag.ask_sop("My spindle is hot") == "fake answer"
    prompt = calls[0]["messages"][0]["content"]
    assert "## 1. Spindle overheating" in prompt
    assert "My spindle is hot" in prompt

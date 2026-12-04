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

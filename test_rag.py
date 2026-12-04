from rag import load_chunks


def test_load_chunks_count():
    assert len(load_chunks()) == 6


def test_each_chunk_starts_with_heading():
    assert all(chunk.startswith("## ") for chunk in load_chunks())


def test_first_chunk_is_section_one():
    assert load_chunks()[0].startswith("## 1.")

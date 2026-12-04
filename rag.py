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

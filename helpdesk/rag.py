from pathlib import Path

import chromadb

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"

# uses chroma's built-in local embedding model, so search works without any api key
_collection = None


def collection():
    global _collection
    if _collection is None:
        client = chromadb.PersistentClient(path=str(ROOT / "chroma_db"))
        _collection = client.get_or_create_collection("policies")
        if _collection.count() == 0:
            index(_collection)
    return _collection


def index(col):
    ids, texts, metas = [], [], []
    for path in sorted(DOCS.glob("*.md")):
        title = path.read_text(encoding="utf-8").splitlines()[0].lstrip("# ")
        chunks = [c.strip() for c in path.read_text(encoding="utf-8").split("\n\n") if c.strip()][1:]
        for i, chunk in enumerate(chunks):
            ids.append(f"{path.stem}-{i}")
            texts.append(f"{title}: {chunk}")
            metas.append({"source": path.name})
    col.add(ids=ids, documents=texts, metadatas=metas)


def search(question, k=4):
    res = collection().query(query_texts=[question], n_results=k)
    return [(m["source"], d) for m, d in zip(res["metadatas"][0], res["documents"][0])]

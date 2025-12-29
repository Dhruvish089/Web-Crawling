# from sentence_transformers import SentenceTransformer
# import faiss, os, pickle

# model = SentenceTransformer("all-MiniLM-L6-v2")

# def save_embeddings(site_id, docs):
#     vectors = model.encode([d["text"] for d in docs])
#     index = faiss.IndexFlatL2(vectors.shape[1])
#     index.add(vectors)

#     os.makedirs("data/vectors", exist_ok=True)
#     faiss.write_index(index, f"data/vectors/{site_id}.index")

#     with open(f"data/vectors/{site_id}.pkl", "wb") as f:
#         pickle.dump(docs, f)

from sentence_transformers import SentenceTransformer
import faiss, os, pickle

model = SentenceTransformer("all-MiniLM-L6-v2")

def save_embeddings(site_id, docs, metadata=None):
    """
    site_id: str
    docs: list of dicts with 'url', 'title', 'text'
    metadata: optional list of dicts with DB info (like crawl_id)
    """
    if metadata is None:
        metadata = [{} for _ in docs]

    # Attach metadata to docs
    docs_with_meta = []
    for doc, meta in zip(docs, metadata):
        doc_copy = doc.copy()
        doc_copy.update(meta)
        docs_with_meta.append(doc_copy)

    # Generate embeddings
    vectors = model.encode([d["text"] for d in docs_with_meta])

    # Build FAISS index
    index = faiss.IndexFlatL2(vectors.shape[1])
    index.add(vectors)

    # Save index and docs
    os.makedirs("data/vectors", exist_ok=True)
    faiss.write_index(index, f"data/vectors/{site_id}.index")
    with open(f"data/vectors/{site_id}.pkl", "wb") as f:
        pickle.dump(docs_with_meta, f)

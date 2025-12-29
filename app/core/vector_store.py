import faiss, pickle
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def search(site_id, question, top_k=5):
    index = faiss.read_index(f"data/vectors/{site_id}.index")

    with open(f"data/vectors/{site_id}.pkl", "rb") as f:
        docs = pickle.load(f)

    q_vector = model.encode([question])
    _, idx = index.search(q_vector, top_k)

    return [docs[i] for i in idx[0]]
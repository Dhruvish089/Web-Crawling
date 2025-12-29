import faiss, pickle
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve_context(site: str, question: str):
    index = faiss.read_index(f"data/vectors/{site}.index")

    with open(f"data/vectors/{site}.pkl", "rb") as f:
        docs = pickle.load(f)

    q_vector = model.encode([question])
    _, I = index.search(q_vector, 5)

    return docs, I[0]
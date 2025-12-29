from fastapi import APIRouter
from app.core.query import retrieve_context
from app.core.llm import ask_llm

router = APIRouter()

@router.get("/")
def ask(site: str, question: str, use_local: bool = False):
    docs, indices = retrieve_context(site, question)

    context = "\n\n".join([docs[i]["text"] for i in indices])

    prompt = f"""
You are an AI assistant answering using ONLY the content below.

Content:
{context}

Question:
{question}

Answer clearly and accurately.
"""

    answer = ask_llm(prompt, use_local)

    return {
        "answer": answer,
        "sources": [docs[i]["url"] for i in indices]
    }

# @router.get("/")
# def ask(site: str, question: str):
#     results = search(site, question)
#     answer = "\n".join([r["content"] for r in results])
#     return {
#         "answer": answer[:2000],
#         "sources": [r["url"] for r in results]
#     }

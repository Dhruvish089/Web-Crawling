from fastapi import FastAPI
from crawler.crawler import crawl
from embeddings.embedder import create_embeddings
from api.query import ask_question
from urllib.parse import urlparse

app = FastAPI()

@app.post("/crawl")
def crawl_site(url: str):
    domain = urlparse(url).netloc
    data = crawl(url, domain)
    create_embeddings(data, domain)
    return {"status": "done", "pages": len(data)}

@app.get("/ask")
def ask(site: str, question: str):
    return ask_question(site, question)

from fastapi import FastAPI
from app.api.crawl import router as crawl_router
from app.api.chat import router as chat_router

import db.database

app = FastAPI(title="Website AI Engine")

app.include_router(crawl_router, prefix="/crawl")
app.include_router(chat_router, prefix="/chat")
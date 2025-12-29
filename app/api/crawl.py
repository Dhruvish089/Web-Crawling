from fastapi import APIRouter
from app.core.crawler import crawl_website, save_as_txt
from app.core.embeddings import save_embeddings
from urllib.parse import urlparse

router = APIRouter()

@router.post("/")
def crawl(url: str):
    domain = urlparse(url).netloc

    data = crawl_website(url)

    txt_file = save_as_txt(domain, data)

    save_embeddings(domain, data)

    return {
        "status": "done",
        "pages": len(data),
        "txt_file": txt_file,
        "data": data,
    }

# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session
# from urllib.parse import urlparse
# import json

# from db.database import get_db
# from models.crawl import Crawl
# from app.core.crawler import crawl_website, save_as_txt
# from app.core.embeddings import save_embeddings

# router = APIRouter()

# @router.post("/")
# def crawl(url: str, db: Session = Depends(get_db)):
#     domain = urlparse(url).netloc

#     # Crawl all pages
#     pages = crawl_website(url)

#     # Convert pages list to JSON string
#     raw_json = json.dumps(pages)

#     # Check if domain already exists
#     crawl_row = db.query(Crawl).filter(Crawl.domain == domain).first()
#     # if crawl_row:
#     #     # Update existing row
#     #     crawl_row.raw_data = raw_json
#     #     crawl_row.status = "success"
#     # else:
#     #     # Create new row
#     #     crawl_row = Crawl(domain=domain, raw_data=raw_json, status="success")
#     #     db.add(crawl_row)

#     # db.commit()
#     # db.refresh(crawl_row)

#     # Save TXT file if needed
#     txt_file = save_as_txt(domain, pages)

#     # Save embeddings for all pages
#     save_embeddings(domain, pages)

#     return {
#         "status": "done",
#         "domain": domain,
#         "crawl_id": crawl_row.id,
#         "pages_count": len(pages),
#         "txt_file": txt_file,
#         "data": pages,
#     }



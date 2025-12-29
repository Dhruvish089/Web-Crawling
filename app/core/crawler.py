import os
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse

def crawl_website(start_url: str, max_pages=400):
    visited = set()
    to_visit = [start_url]
    pages = []

    domain = urlparse(start_url).netloc

    while to_visit and len(visited) < max_pages:
        url = to_visit.pop(0)

        if url in visited:
            continue

        try:
            r = requests.get(url, timeout=10)
            soup = BeautifulSoup(r.text, "html.parser")

            text = soup.get_text(separator=" ", strip=True)
            pages.append({
                "url": url,
                "text": text[:500000]
            })

            visited.add(url)

            for link in soup.find_all("a", href=True):
                next_url = urljoin(url, link["href"])
                if urlparse(next_url).netloc == domain:
                    to_visit.append(next_url)

        except Exception as e:
            print(f"❌ Failed {url}: {e}")

    return pages

# import os
# import requests
# from bs4 import BeautifulSoup
# from urllib.parse import urljoin, urlparse

# def crawl_website(start_url: str, max_pages=400):
#     visited = set()
#     to_visit = [start_url]
#     pages = []

#     domain = urlparse(start_url).netloc

#     while to_visit and len(visited) < max_pages:
#         url = to_visit.pop(0)

#         if url in visited:
#             continue

#         try:
#             r = requests.get(
#                 url,
#                 timeout=10,
#                 headers={"User-Agent": "Mozilla/5.0"}
#             )

#             soup = BeautifulSoup(r.text, "html.parser")

#             # ✅ extract title safely
#             title = (
#                 soup.title.string.strip()
#                 if soup.title and soup.title.string
#                 else None
#             )

#             text = soup.get_text(separator=" ", strip=True)

#             pages.append({
#                 "url": url,
#                 "title": title,          # 👈 added
#                 "text": text[:500000]
#             })

#             visited.add(url)

#             for link in soup.find_all("a", href=True):
#                 next_url = urljoin(url, link["href"])
#                 if (
#                     urlparse(next_url).netloc == domain
#                     and next_url not in visited
#                     and next_url not in to_visit
#                 ):
#                     to_visit.append(next_url)

#         except Exception as e:
#             print(f"❌ Failed {url}: {e}")

#     return pages

def save_as_txt(site: str, pages: list):
    os.makedirs("data/raw", exist_ok=True)

    file_path = f"data/raw/{site}.txt"

    with open(file_path, "w", encoding="utf-8") as f:
        for page in pages:
            f.write(f"URL: {page['url']}\n")
            f.write("=" * 80 + "\n")
            f.write(page["text"])
            f.write("\n\n")

    return file_path

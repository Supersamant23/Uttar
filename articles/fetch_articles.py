"""Downloads the help articles listed in articles.csv as web pages.

    python articles/fetch_articles.py
"""
import csv
import time
import urllib.request
from pathlib import Path

ARTICLE_LIST = Path("AI_Evaluation_Dataset/documents/articles.csv")
PAGES = Path("articles/html")

PAGES.mkdir(parents=True, exist_ok=True)
with open(ARTICLE_LIST, encoding="utf-8-sig", newline="") as file:
    articles = list(csv.DictReader(file))

for article in articles:
    request = urllib.request.Request(article["url"], headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request, timeout=60) as page:
        (PAGES/f"{article['article_id']}.html").write_bytes(page.read())
    print(article["article_id"], article["title"])
    time.sleep(0.5)          # go easy on the website

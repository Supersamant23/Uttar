"""Turns the downloaded pages into the plain text that the notebooks read.

    python articles/extract_articles.py
"""
import re
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString

PAGES = Path("articles/html")
TEXT = Path("AI_Evaluation_Dataset/documents/text")

def article_text(html):
    """The article with one paragraph, list item or table row per line."""
    page = BeautifulSoup(html, "lxml")
    title = page.select_one("h1.article-title").get_text(strip=True)
    body = page.select_one("#articleContent") or page.select_one("d360-article-content")

    for tag in body(["script", "style", "svg"]):
        tag.decompose()
    for row in body("tr"):
        cells = [re.sub(r"\s+", " ", cell.get_text(" ", strip=True)) for cell in row(["td", "th"])]
        row.replace_with("\n" + " | ".join(cells) + "\n")
    for item in body("li"):
        item.insert(0, NavigableString("\n- "))
    for heading in body(["h2", "h3", "h4"]):
        heading.insert(0, NavigableString("\n\n## "))
        heading.append("\n")
    for block in body(["p", "div", "br", "ul", "ol"]):
        block.append("\n")

    text = body.get_text().replace("\xa0", " ").replace("\u200b", "")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r" ?\n ?", "\n", text)
    text = re.sub(r"- \n+", "- ", text)          # keep a list item on the same line as its dash
    text = re.sub(r"\n{2,}", "\n", text).strip()
    return f"# {title}\n{text}\n"

TEXT.mkdir(parents=True, exist_ok=True)
for page in sorted(PAGES.glob("*.html")):
    (TEXT/f"{page.stem}.txt").write_text(article_text(page.read_text(encoding="utf-8")), encoding="utf-8")
    print(page.stem)

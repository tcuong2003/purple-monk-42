import os
import requests
from markdownify import markdownify as md

BASE_URL = "https://support.optisigns.com/api/v2/help_center/articles.json"
OUT_DIR = "articles"

os.makedirs(OUT_DIR, exist_ok=True)

def fetch_articles():
    articles = []
    url = BASE_URL

    while url and len(articles) < 30:
        res = requests.get(url)
        res.raise_for_status()
        data = res.json()
        articles.extend(data.get("articles", []))
        url = data.get("next_page")

    return articles[:30]

def save_article(article):
    title = article["title"]
    slug = article["html_url"].split("/")[-1]
    html = article["body"]
    markdown = md(html)

    content = f"""# {title}

{markdown}

---
Article URL: {article['html_url']}
Last Updated: {article['updated_at']}
---
"""

    path = os.path.join(OUT_DIR, f"{slug}.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)

def main():
    articles = fetch_articles()
    print(f"Fetched {len(articles)} articles")

    for a in articles:
        save_article(a)

    print("Done writing markdown files")

if __name__ == "__main__":
    main()

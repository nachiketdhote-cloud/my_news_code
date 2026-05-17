import feedparser
import requests
from urllib.parse import quote
from bs4 import BeautifulSoup
from extractor_news import extract_article

def fetch_news(query, num_articles=10):
    date_restricted_query = f"{query} when:20d"
    rss_url = f"https://news.google.com/rss/search?q={quote(date_restricted_query) }"
    feed = feedparser.parse(rss_url)
    news_items = feed.entries[:num_articles]

    articles = []
    for item in news_items:
        title = item.title
        link = item.link
        published = item.published
        content = extract_article(item.link)
        
        articles.append({
            "title": title,
            "link": link,
            "published": published,
            "content =": content
        })
        

    return articles
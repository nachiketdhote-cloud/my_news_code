import os
from dotenv import load_dotenv
from extractor_news import extract_article

# Load variables from .env into environment
load_dotenv()

import finnhub
import yfinance as yf
from datetime import datetime, timedelta, timezone

# def fetch_yh_news(ticker):
#     days_threshold = 20
#     twenty_days_ago = datetime.now(timezone.utc) - timedelta(days=days_threshold)

#     cls = yf.Search(ticker, max_results=10, news_count=10, lists_count=10)
#     #print(cls.news)
#     for item in cls.news:
#         title = item['title']
#         link = item['link']
#         published = item['providerPublishTime']
#         content = extract_article(item['link'])
        
#         articles.append({
#             "title": title,
#             "link": link,
#             "published": published,
#             "content": content
#         })   
#     return articles



def fetch_finhub_news(query):

    """This function provides the latest news articles related to the specified stock ticker or company name using the Finnhub API."""
    articles = []
    current_date = datetime.now().strftime("%Y-%m-%d")
    thirty_days_back = (datetime.now() - timedelta(days=30)).strftime("%Y-%m-%d") #Last 30 Days news


    finnhub_client = finnhub.Client(api_key="d7v4t71r01qp7l712d50d7v4t71r01qp7l712d5g")

    news_list = (finnhub_client.company_news(f"{query}", _from=thirty_days_back, to=current_date))
    

    for item in news_list:
        title = item['headline']
        link = item['url']
        published = item['datetime']
        summary = item['summary']
        #content = extract_article(item['url'])
        
        articles.append({
            "title": title,
            "link": link,
            "published": published,
            "summary": summary
           # "content": content
        }) 
    return articles

#fetch_finhub_news("TSLA")    
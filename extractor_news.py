import trafilatura
#from sentiment_analysis import fetch_news, analyze_sentiment

def extract_article(url):
    downloaded = trafilatura.fetch_url(url)

    if downloaded:
        text = trafilatura.extract(downloaded)
        return text
    return None

# news="https://finance.yahoo.com/markets/stocks/articles/teslas-250m-berlin-expansion-strengthen-151900304.html"
# article = extract_article(news)
# print(article)

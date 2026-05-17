from fetch_yh_news import   fetch_finhub_news
from fetch_news import fetch_news
from extractor_news import extract_article  
from dedup_news import remove_duplicates
from summarizer_news import summarize_article, generate_final_summary
from sentiment import get_sentiment,sentiment_summary

ticker = input("Enter the stock ticker or company name: ")


#all_articles = []
all_articles= fetch_finhub_news(ticker)

        #print(all_articles)

print(f"Total articles fetched: {len(all_articles)}")
#print(f"Sample article: {all_articles} ")

#Remove Duplicate news
unique_articles = remove_duplicates([article['title'] + " : " + article['summary'] for article in all_articles])
#unique_articles = remove_duplicates(all_articles)
print(f"Unique articles after deduplication: {len(unique_articles)}")

#Extract and Summarize
summaries = summarize_article(unique_articles)
print("Extract & Summaries are completed..")

#Get Sentiment 
sentiments = []
for article_text in unique_articles:
    sentiment_result = get_sentiment(article_text)
    sentiments.append(sentiment_result)

final_sentiment_summary = sentiment_summary(ticker, sentiments)    
print("Captured the sentiments....")


#Generate Final Summary
final_summary = generate_final_summary(ticker, summaries)
print("\n--- Final Summary ---")
print(final_summary)
print(f"sentiments: {final_sentiment_summary} ")

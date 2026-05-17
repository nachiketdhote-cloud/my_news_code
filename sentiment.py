from transformers import pipeline
from openai import OpenAI
import os
from dotenv import load_dotenv
load_dotenv()

client = OpenAI(
    base_url="https://api.ai-gateway.tigeranalytics.com/v1",  # AI-gateway Base URL
    api_key="sk-A_owROHXoRb1Yh1Isgxy_Q"
)

classifier = pipeline("sentiment-analysis", model="ProsusAI/finbert")

def get_sentiment(text):
    result = classifier(text[:512])[0]
    return result

def sentiment_summary(ticker: str, sentiment: dict):

    combined = sentiment

    prompt = f"""
    You are a news sentiment analyst.

    Analyze all sentiment score with their lables and calculate the overall seniment for  {ticker}.

    Produce:
    1. Positive
    2. Negative
    3. Neutral
  

    News:
    {combined}
    """

    response = client.chat.completions.create(
        model="gpt-5-nano",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0.1
    )

    return response.choices[0].message.content
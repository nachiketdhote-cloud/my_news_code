from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(
    base_url="https://api.ai-gateway.tigeranalytics.com/v1",  # AI-gateway Base URL
    api_key="sk-A_owROHXoRb1Yh1Isgxy_Q"
)

def summarize_article(article_textt):
    prompt = f"""You are a financial news analyst. Summarize the news article in a concise manner in the follwoing sections:
    1. Key Highlights: Core Developments.
    2. Market Impact: Describe how this news might affect the stock market or specific industries.
    3. Bullish/Bearish implications.

    Article:
     {article_textt} 
    """
    
    response = client.chat.completions.create(
        model="gpt-5-nano",
        messages=[
            {"role": "system", "content": "You are a helpful financial news analyst that summarizes news articles."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.2
    )
    
    summary = response.choices[0].message.content.strip()
    return summary


def generate_final_summary(ticker, summaries):

    combined = "\n\n".join(summaries)

    prompt = f"""
    You are a hedge fund research analyst for a financial portfolio AI.

    Analyze all summarized news for {ticker}.

    Produce:
    1. Determine overall sentiment in 2-3 lines
    2. Mention major positive themes in 2-3 lines
    3. Mention major risks in 2-3 lines
    4. Generate concise 2-3 line summary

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
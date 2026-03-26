import pandas as pd
from textblob import TextBlob

df = pd.read_csv("data/clean_news.csv")

def get_sentiment(text):
    return TextBlob(str(text)).sentiment.polarity

df["sentiment"] = df["title"].apply(get_sentiment)

df.to_csv("data/final_news.csv", index=False)

print("Sentiment added!")
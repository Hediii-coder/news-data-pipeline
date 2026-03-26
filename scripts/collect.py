import requests
import pandas as pd

API_KEY = "0822f07091e743bfb3230f9fbb0f57fe"

url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={API_KEY}"

response = requests.get(url)
data = response.json()

articles = data["articles"]

df = pd.DataFrame(articles)
df = df[["source", "author", "title", "description", "publishedAt"]]

df.to_csv("data/raw_news.csv", index=False)

print("Data collected!")
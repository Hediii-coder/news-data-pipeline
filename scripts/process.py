import pandas as pd

df = pd.read_csv("data/raw_news.csv")

df.dropna(subset=["title"], inplace=True)
df.drop_duplicates(subset=["title"], inplace=True)

df["publishedAt"] = pd.to_datetime(df["publishedAt"])

df.to_csv("data/clean_news.csv", index=False)

print("Data cleaned!")
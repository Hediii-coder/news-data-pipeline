import pandas as pd
import sqlite3

conn = sqlite3.connect("database/news.db")

df = pd.read_csv("data/final_news.csv")

df.to_sql("news", conn, if_exists="replace", index=False)

conn.close()

print("Stored in database!")
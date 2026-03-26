import streamlit as st
import sqlite3
import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db_path = os.path.join(BASE_DIR, "../database/news.db")

conn = sqlite3.connect(db_path)
df = pd.read_sql("SELECT * FROM news", conn)
conn.close()

st.title("News Sentiment Dashboard")
st.write("### Latest News")
st.dataframe(df)
st.write("### Sentiment Distribution")
st.bar_chart(df["sentiment"])
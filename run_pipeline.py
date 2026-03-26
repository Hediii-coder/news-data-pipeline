import os

os.system("python scripts/collect.py")
os.system("python scripts/process.py")
os.system("python scripts/sentiment.py")
os.system("python scripts/store.py")
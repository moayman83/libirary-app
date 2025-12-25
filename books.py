import pandas as pd
import os

BOOKS_FILE = "data/books.csv"

def init_books():
    if not os.path.exists(BOOKS_FILE):
        df = pd.DataFrame(columns=["id", "title", "status"])
        df.to_csv(BOOKS_FILE, index=False)

def add_book(title):
    init_books()
    df = pd.read_csv(BOOKS_FILE)
    book_id = len(df) + 1
    df.loc[len(df)] = [book_id, title, "Available"]
    df.to_csv(BOOKS_FILE, index=False)

def get_all_books():
    init_books()
    return pd.read_csv(BOOKS_FILE)

def search_books(keyword):
    df = get_all_books()
    return df[df["title"].str.contains(keyword, case=False)]

def update_status(book_id, status):
    df = get_all_books()
    df.loc[df["id"] == book_id, "status"] = status
    df.to_csv(BOOKS_FILE, index=False)
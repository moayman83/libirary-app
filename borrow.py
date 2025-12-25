import pandas as pd
import os
from datetime import datetime, timedelta
import books

BORROW_FILE = "data/borrowed.csv"

def init_borrow():
    if not os.path.exists(BORROW_FILE):
        df = pd.DataFrame(columns=["username", "book_id", "due_date"])
        df.to_csv(BORROW_FILE, index=False)

def borrow_book(username, book_id):
    init_borrow()
    df = pd.read_csv(BORROW_FILE)
    due_date = datetime.now() + timedelta(days=7)

    df.loc[len(df)] = [username, book_id, due_date]
    df.to_csv(BORROW_FILE, index=False)

    books.update_status(book_id, "Borrowed")

def return_book(book_id):
    init_borrow()
    df = pd.read_csv(BORROW_FILE)
    df = df[df["book_id"] != book_id]
    df.to_csv(BORROW_FILE, index=False)

    books.update_status(book_id, "Available")

def get_borrowed():
    init_borrow()
    return pd.read_csv(BORROW_FILE)
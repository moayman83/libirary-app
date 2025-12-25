import pandas as pd
from datetime import datetime

def check_due_books():
    try:
        df = pd.read_csv("data/borrowed.csv")
        df["due_date"] = pd.to_datetime(df["due_date"])
        overdue = df[df["due_date"] < datetime.now()]
        return overdue
    except:
        return pd.DataFrame()
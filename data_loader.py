import pandas as pd
import sys
import os

COLUMNS_NEEDED = ["Artist", "Album", "Genre", "Suggested By", "Link"]

def get_base_path():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

def load_albums(filename):
    filepath = os.path.join(get_base_path(), filename)
    df = pd.read_excel(filepath)
    df.columns = df.columns.str.strip()
    df = df[COLUMNS_NEEDED]
    df = df.apply(lambda col: col.str.strip() if col.dtype == "object" else col)
    df["Link"] = df["Link"].where(df["Link"].notna(), None)
    albums = df.to_dict(orient="records")
    return albums
from crawler import cleaner
from indexer import data_tokenizer
from pathlib import Path

import sqlite3

SRC_DIR = Path(__file__).resolve().parent

DATA_DIR = SRC_DIR.parent / "data"

DATA_DIR.mkdir(parents=True, exist_ok=True)

def user_search_tokenizer(user_search):
    cleaned_search = cleaner(user_search)
    tokenized_search = data_tokenizer(cleaned_search)
    return tokenized_search

def data_lookup(tokens, db_name=DATA_DIR / "frugal.db"):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    for token in tokens:
        cursor.execute("""
            SELECT page_id, frequency FROM inverted_index WHERE word = ?
                    """, (token,))
        cursor.fetchall()


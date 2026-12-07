from crawler import cleaner
from indexer import data_tokenizer
from pathlib import Path

from collections import defaultdict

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
    
    data_list = []
    
    for token in tokens:
        cursor.execute("""
            SELECT page_id, frequency FROM inverted_index WHERE word = ?
                    """, (token,))
        items = cursor.fetchall()
        for item in items:
            data_list.append(item)
    
    conn.close()
    return data_list

def ranker(data_list):
    frequency_map = defaultdict(int)
    
    for page_id, frequency in data_list:
        frequency_map[page_id] += frequency
        
    sorted_frequency_map = dict(sorted(frequency_map.items(), key=lambda item: item[1], reverse=True))

    return sorted_frequency_map

def translator(frequency_map, db_name=DATA_DIR / "frugal.db"):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    url_map = {}
    
    for page_id, _ in  frequency_map.items():
        cursor.execute("""
            SELECT url, title FROM pages_data WHERE id = ?
                       """, (page_id,))
        data = cursor.fetchone()
        if data:
            url, title = data
            url_map[url] = title
    
    conn.close()
    return url_map
        
        
a = data_lookup(user_search_tokenizer('mystery travel'))
b = ranker(a)
c = translator(b)
print(c)
from pathlib import Path
import sqlite3


SRC_DIR = Path(__file__).resolve().parent

DATA_DIR = SRC_DIR.parent / "data"

DATA_DIR.mkdir(parents=True, exist_ok=True)

def init_table(db_name=DATA_DIR / "frugal.db"):
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS pages_data(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT UNIQUE NOT NULL,
            title TEXT, 
            content TEXT
        )
                   """)
    
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS inverted_index(
            word TEXT NOT NULL,
            page_id INTEGER NOT NULL,
            frequency INTEGER NOT NULL,
            PRIMARY KEY (word, page_id),
            FOREIGN KEY (page_id) REFERENCES pages(id)
        )
                   """)
    
    cursor.execute("CREATE INDEX IF NOT EXISTS idx_word ON inverted_index(word)")
    
    conn.commit()
    return conn

def save_to_db(page_data, inverted_index, db_name=DATA_DIR / "frugal.db"):
    conn = init_table(db_name)
    cursor = conn.cursor()
    
    url_to_id = {}

    for url, data in page_data.items():
        cursor.execute("""
            INSERT OR REPLACE INTO pages_data (url, title, content) VALUES (?, ?, ?)
                       """, (url, data['title'], data['content']))
        cursor.execute("SELECT id FROM pages_data WHERE url = ?", (url,))
        url_to_id[url] = cursor.fetchone()[0]
        
    index_row = []
    for word, url_counts in inverted_index.items():
        for url, count in url_counts.items():
            page_id = url_to_id[url]
            index_row.append((word, page_id, count))
            
    cursor.executemany("""
        INSERT OR REPLACE INTO inverted_index (word, page_id, frequency) VALUES (?, ?, ?)
                       """, index_row)
    
    conn.commit()
    conn.close()
    print(f"\nSaved {len(page_data)} pages and {len(index_row)} index entries to {db_name}.\n")
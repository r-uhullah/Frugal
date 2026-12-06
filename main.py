from src.crawler import crawler
from src.indexer import indexer
from src.database import save_to_db

if __name__ == "__main__":
    url = 'https://books.toscrape.com/'
    page_data = crawler(url, 1000)
    indexed_data = indexer(page_data)
    save_to_db(page_data, indexed_data)
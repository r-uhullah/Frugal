import re
import time
from urllib.parse import urljoin, urlparse

import requests
from bs4 import BeautifulSoup

# from indexer import indexer
# from database import save_to_db


# Fetch data from one url at a time using requests and lxml
def fetch(url):
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'lxml')
        return soup
    except requests.exceptions.HTTPError as error:
        print(f"Page failed to load: {error}")
        

# Finding and storing all the links in the page
def get_links(soup, url):
    base_domain = urlparse(url).netloc
    
    internal_links = set()
    external_links = set()
    
    for tag in soup.find_all('a', href=True):
        full_link = urljoin(url, tag['href'])
        parsed = urlparse(full_link)
        
        if parsed.scheme not in ['http', 'https']:
            continue
        
        clean_link = full_link.split('#')[0].rstrip('/')
        
        if parsed.netloc == base_domain:
            internal_links.add(clean_link)
        else:
            external_links.add(clean_link)
            
    return internal_links, external_links

# To clean the text 
def cleaner(text):
    cleaned_text = re.sub(r'[^\w\s]', '', text).lower()
    return cleaned_text

# Uses other functions and gets the text conten and other url's from the site
def crawler(start_url, max_limit=5):
    queue = [start_url]
    visited_sites = set()   
    page_data =  {}

    while queue and len(visited_sites) < max_limit:
        current_link = queue.pop(0)
        
        if current_link in visited_sites:
            continue
        
        visited_sites.add(current_link)
        print(f"Crawling: {current_link}...")
        
        soup = fetch(current_link)
        if not soup:
            continue
        
        for junk in soup(['style', 'script']):
            junk.decompose()
            
        internal_links, _ = get_links(soup, current_link)
        
        text = soup.get_text(separator=' ').strip()
        cleaned_text = cleaner(text)
        title = soup.title.string.strip() if soup.title and soup.title.string else "No Title"
        
        page_data[current_link] = {
            'title': title,
            'content': cleaned_text
        }

        for link in internal_links:
            if link not in visited_sites and link not in queue:
                queue.append(link)
        
        print(f"\nSites in queus: {len(queue)}\n")
        # time.sleep(1)
        
    return page_data
    
# if __name__ == "__main__":
#     url = 'https://webscraper.io/test-sites'
#     page_data = crawler(url, 50)
#     indexed_data = indexer(page_data)
    # print(indexed_data)
    # save_to_db(page_data, indexed_data)

    # soup = fetch(url)
    # internal_links, _ = get_links(soup, url)
    
    # for link in internal_links:
    #     print(link)
        
    
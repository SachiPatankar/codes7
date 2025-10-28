import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
from collections import deque
import time
import re
import json

def simple_web_crawler(start_url: str, max_pages: int = 10):
    """
    Crawls a website starting from start_url, staying on the same domain.
    
    Args:
        start_url: The URL to begin crawling from.
        max_pages: The maximum number of pages to visit.
    """
    
    print(f"Starting crawl from: {start_url}")
    print(f"Maximum pages to crawl: {max_pages}")
    print("-" * 30)

    # Use a deque for an efficient FIFO queue
    queue = deque([start_url])
    
    # Use a set to keep track of visited URLs to avoid re-crawling and loops
    visited = set([start_url])
    
    # Get the base domain to ensure we don't crawl external sites
    base_domain = urlparse(start_url).netloc
    
    pages_crawled = 0

    while queue and pages_crawled < max_pages:
        
        # 1. Get the next URL from the queue
        current_url = queue.popleft()
        pages_crawled += 1
        
        print(f"[{pages_crawled}/{max_pages}] Crawling: {current_url}")

        try:
            # 2. Fetch the page content
            # Set a timeout and user-agent to be polite
            headers = {
                'User-Agent': 'SimplePythonCrawler/1.0'
            }
            response = requests.get(current_url, headers=headers, timeout=5)
            
            # Check if the request was successful
            response.raise_for_status() 
            
            # Check if content type is HTML
            if 'text/html' not in response.headers.get('Content-Type', ''):
                print(f"  > Skipped (Not HTML): {current_url}")
                continue

            # 3. Parse the HTML
            soup = BeautifulSoup(response.text, 'html.parser')
            
            # 4. Find all links (<a> tags with an href)
            for a_tag in soup.find_all('a', href=True):
                href = a_tag['href']
                
                # Use urljoin to handle relative links (e.g., "/about-us")
                full_url = urljoin(current_url, href)
                
                # Clean the URL (remove fragments like #section)
                full_url = full_url.split('#')[0]
                
                # 5. Validate and add new links to the queue
                
                # Check if it's in the same domain
                if urlparse(full_url).netloc == base_domain:
                    # Check if it hasn't been visited or queued
                    if full_url not in visited:
                        visited.add(full_url)
                        queue.append(full_url)
                        # print(f"  > Found new link: {full_url}")

        except requests.exceptions.RequestException as e:
            print(f"  > Error crawling {current_url}: {e}")
        except Exception as e:
            print(f"  > An unexpected error occurred: {e}")
            
        # Be polite: wait a bit before the next request
        time.sleep(0.1) 

    print("-" * 30)
    print(f"Crawl finished. Visited {pages_crawled} pages.")
    print(f"Total unique pages found: {len(visited)}")

    # --- New: Save visited links to JSON ---
    json_filename = "visited_links.json"
    print(f"\nSaving visited links to {json_filename}...")
    
    try:
        # Convert the set to a list, as JSON doesn't support sets
        visited_list = sorted(list(visited)) # Sorted for consistent output
        
        with open(json_filename, 'w', encoding='utf-8') as f:
            json.dump(visited_list, f, indent=4)
            
        print(f"Successfully saved {len(visited_list)} links to {json_filename}")
    except IOError as e:
        print(f"Error saving links to JSON: {e}")
    except Exception as e:
        print(f"An unexpected error occurred during JSON save: {e}")
    # --- End of new code ---


if __name__ == "__main__":
    # --- Installation ---
    # This script requires two external libraries:
    # 1. requests (for fetching web pages)
    # 2. beautifulsoup4 (for parsing HTML)
    #
    # You can install them using pip:
    # pip install requests beautifulsoup4
    # --------------------
    
    # We will use 'http://books.toscrape.com', a website
    # designed for scraping practice.
    SEED_URL = "http://books.toscrape.com/"
    
    simple_web_crawler(SEED_URL, max_pages=15)


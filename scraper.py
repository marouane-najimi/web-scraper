"""Placeholder web scraper: collects books into a pandas DataFrame.

Install:  pip install requests beautifulsoup4 pandas
Run:      python scraper.py
Import:   from scraper import scrape
"""
import time
from urllib.parse import urljoin

import pandas as pd
import requests
from bs4 import BeautifulSoup

START_URL = "https://books.toscrape.com/"  # public practice site


def parse_page(html: str, page_url: str) -> list[dict]:
    """Extract one record per book. Edit the selectors for your own site."""
    soup = BeautifulSoup(html, "html.parser")
    records = []
    for item in soup.select("article.product_pod"):
        link = item.select_one("h3 a")
        price = item.select_one(".price_color").get_text(strip=True)
        records.append({
            "title": link["title"],
            "price_gbp": float(price.lstrip("Â£")),
            "rating": item.select_one("p.star-rating")["class"][-1],
            "in_stock": "In stock" in item.select_one(".availability").get_text(),
            "url": urljoin(page_url, link["href"]),
        })
    return records


def scrape(start_url: str = START_URL, max_pages: int = 3, delay: float = 1.0) -> pd.DataFrame:
    """Follow 'next' links and return all records as a DataFrame."""
    records, url = [], start_url
    with requests.Session() as session:
        session.headers["User-Agent"] = "placeholder-scraper/0.1"
        for _ in range(max_pages):
            response = session.get(url, timeout=10)
            response.raise_for_status()
            response.encoding = "utf-8"
            records.extend(parse_page(response.text, url))

            next_link = BeautifulSoup(response.text, "html.parser").select_one("li.next a")
            if not next_link:
                break
            url = urljoin(url, next_link["href"])
            time.sleep(delay)  # be polite to the server

    df = pd.DataFrame(records)
    if not df.empty:
        df["rating"] = df["rating"].map({"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5})
    return df


if __name__ == "__main__":
    books = scrape()
    print(books.head())
    books.to_csv("books.csv", index=False)
    print(f"Saved {len(books)} rows to books.csv")

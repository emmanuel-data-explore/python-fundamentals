"""
Project 02 - Web Scraper (requests + BeautifulSoup)
---------------------------------------------------
Scrapes quotes from a practice site (quotes.toscrape.com) and saves to CSV.
Install: pip install requests beautifulsoup4
Run:     python web_scraper.py
"""

import csv
from pathlib import Path

try:
    import requests
    from bs4 import BeautifulSoup
except ImportError:
    print("Missing packages! Run: pip install requests beautifulsoup4")
    raise SystemExit(1)

URL = "https://quotes.toscrape.com/"
OUTPUT_FILE = Path(__file__).parent / "quotes.csv"


def scrape_quotes(url):
    print(f"Fetching {url} ...")
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")
    results = []

    for card in soup.select(".quote"):
        text = card.select_one(".text").get_text(strip=True)
        author = card.select_one(".author").get_text(strip=True)
        results.append({"author": author, "quote": text})

    return results


def save_to_csv(rows, filepath):
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["author", "quote"])
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    quotes = scrape_quotes(URL)
    for i, q in enumerate(quotes[:5], start=1):
        print(f"{i}. {q['quote']} — {q['author']}")
    save_to_csv(quotes, OUTPUT_FILE)
    print(f"\nSaved {len(quotes)} quotes to {OUTPUT_FILE.name}!")

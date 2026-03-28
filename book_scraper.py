"""
========================================================
📚 Book Scraper — Web Scraping Portfolio Project #2
Author  : Umar Shahzad
GitHub  : https://github.com/umar-data-analyst
LinkedIn: https://www.linkedin.com/in/umar-data-analyst/
Website : https://www.investmentvibe.com/
========================================================

Project Summary:
    Scrapes book data (title, price, availability, rating)
    from books.toscrape.com across multiple pages,
    cleans the data, runs basic analysis, and exports
    the results to CSV.

Skills Demonstrated:
    - HTTP requests & status code handling
    - HTML parsing with BeautifulSoup
    - Data cleaning & transformation
    - Pandas DataFrame operations
    - Data export to CSV
    - Basic data analysis
    - Polite scraping with time.sleep()
"""

import requests
import time
import pandas as pd
from bs4 import BeautifulSoup

# ── Configuration ──────────────────────────────────────────────────────────────

BASE_URL   = "http://books.toscrape.com/catalogue/page-{}.html"
PAGES      = 3        # Number of pages to scrape
SLEEP_SEC  = 1        # Polite delay between requests (seconds)
OUTPUT_CSV = "book_data.csv"

RATING_MAP = {
    "One"  : 1,
    "Two"  : 2,
    "Three": 3,
    "Four" : 4,
    "Five" : 5,
}

# ── Scraper ────────────────────────────────────────────────────────────────────

def scrape_page(page_number):
    """
    Scrape a single catalogue page and return a list of book dicts.
    Returns empty list on failure.
    """
    url      = BASE_URL.format(page_number)
    response = requests.get(url, timeout=10)

    if response.status_code != 200:
        print(f"[WARNING] Failed to load page {page_number} "
              f"(HTTP {response.status_code}) — skipping.")
        return []

    soup  = BeautifulSoup(response.text, "html.parser")
    books = soup.find_all("article", class_="product_pod")

    page_books = []
    for book in books:
        title = book.find("h3").find("a").get("title")

        # Strip currency symbol — handles both £ and its mis-encoded form
        raw_price = book.find("p", class_="price_color").text.strip()
        price     = float(raw_price.replace("Â£", "").replace("£", ""))

        availability_text = book.find(
            "p", class_="instock availability"
        ).text.strip()
        is_available = availability_text.lower() == "in stock"

        rating_word = book.find("p", class_="star-rating").get("class")[1]
        rating      = RATING_MAP.get(rating_word, 0)

        page_books.append({
            "title"       : title,
            "price_gbp"   : price,
            "availability": availability_text,
            "is_available": is_available,
            "rating"      : rating,
        })

    print(f"  ✔ Page {page_number}: {len(page_books)} books scraped.")
    return page_books


def scrape_all_pages(total_pages):
    """Scrape multiple pages and return a cleaned DataFrame."""
    all_books = []

    print(f"\n🕷️  Starting scrape — {total_pages} page(s)\n")

    for page in range(1, total_pages + 1):
        all_books.extend(scrape_page(page))
        if page < total_pages:
            time.sleep(SLEEP_SEC)   # Polite delay — don't hammer the server

    df = pd.DataFrame(all_books)

    # ✅ FIX: dedup BEFORE exporting to CSV
    before = len(df)
    df.drop_duplicates(inplace=True)
    removed = before - len(df)
    if removed:
        print(f"\n🧹 Removed {removed} duplicate row(s).")

    return df


# ── Analysis ───────────────────────────────────────────────────────────────────

def analyse(df):
    """Print a short summary report to the console."""
    print("\n" + "=" * 45)
    print("📊  ANALYSIS SUMMARY")
    print("=" * 45)
    print(f"  Total books scraped  : {len(df)}")
    print(f"  Average price        : £{df['price_gbp'].mean():.2f}")
    print(f"  Cheapest book        : £{df['price_gbp'].min():.2f}")
    print(f"  Most expensive book  : £{df['price_gbp'].max():.2f}")
    print(f"  Books in stock       : {df['is_available'].sum()}")
    print(f"  Books out of stock   : {(~df['is_available']).sum()}")
    print(f"  Average rating       : {df['rating'].mean():.2f} / 5")
    print("=" * 45)
    print("\n⭐  Rating Distribution:")
    print(df["rating"].value_counts().sort_index().to_string())


# ── Entry Point ────────────────────────────────────────────────────────────────

def main():
    df = scrape_all_pages(PAGES)

    df.to_csv(OUTPUT_CSV, index=False)
    print(f"\n💾  Data saved → {OUTPUT_CSV}  ({len(df)} rows)")

    analyse(df)
    print("\n✅  Scraping complete!\n")


if __name__ == "__main__":
    main()

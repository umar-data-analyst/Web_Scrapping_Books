# 📚 Book Scraper — Web Scraping Portfolio Project #2

**Author:** Umar Shahzad  
**GitHub:** [umar-data-analyst](https://github.com/umar-data-analyst)  
**LinkedIn:** [umar-data-analyst](https://www.linkedin.com/in/umar-data-analyst/)  
**Website:** [investmentvibe.com](https://www.investmentvibe.com/)

---

## 🧾 Short Description

A Python web scraper that collects book titles, prices, stock availability, and ratings from [books.toscrape.com](http://books.toscrape.com), cleans the data, and exports it to CSV with a console analysis summary.

---

## 📖 Long Description

This project is the second automation in my Data Analyst portfolio. It demonstrates a complete, real-world web scraping workflow using Python.

The scraper targets **books.toscrape.com** — a public sandbox site designed for scraping practice — and extracts structured data across multiple catalogue pages. Each page is fetched with proper error handling and a polite delay between requests. BeautifulSoup parses each page's HTML to extract four fields per book: title, price, availability, and star rating.

Once all pages are scraped, the data is loaded into a **pandas DataFrame**, deduplicated, and exported as a CSV. A short analysis then prints a summary report to the console — average price, cheapest and most expensive books, in-stock count, and rating breakdown.

The project also documents several bugs from the original draft and shows exactly how each was corrected — turning a script that "sort of works" into clean, reliable, portfolio-ready code.

**Skills demonstrated:**
- HTTP requests and status-code handling
- HTML parsing with BeautifulSoup
- Data cleaning and deduplication
- Boolean logic and type correctness
- Pandas DataFrames and CSV export
- Polite scraping with `time.sleep()`
- Clean code structure with functions and docstrings
- Named constants instead of magic numbers

---

## 🛠️ Tech Stack

| Library          | Purpose                                  |
|------------------|------------------------------------------|
| `requests`       | Fetch HTML from each catalogue page      |
| `beautifulsoup4` | Parse HTML and extract book elements     |
| `pandas`         | Build, clean, and export the DataFrame   |
| `time`           | Polite delay between page requests       |

---

## ▶️ How to Run

```bash
# 1. Install dependencies
pip install requests beautifulsoup4 pandas

# 2. Run the scraper
python book_scraper.py
```

Output produced:
- `book_data.csv` — cleaned dataset ready for analysis

---

## 🐛 Bugs Fixed from Original Draft

| # | Bug | Fix |
|---|-----|-----|
| 1 | `is_available` stored raw text instead of `True/False` | Changed to `availability.lower() == "in stock"` |
| 2 | `print(all_books)` inside the book loop | Removed from inner loop |
| 3 | `drop_duplicates()` called *after* CSV export | Moved before `to_csv()` |
| 4 | No `timeout` on `requests.get()` | Added `timeout=10` |
| 5 | `time.sleep()` commented out | Uncommented, placed between pages |
| 6 | URL and page count hardcoded in loop body | Moved to named constants at top |

---

## 📊 Sample Console Output

```
🕷️  Starting scrape — 3 page(s)

  ✔ Page 1: 20 books scraped.
  ✔ Page 2: 20 books scraped.
  ✔ Page 3: 20 books scraped.

💾  Data saved → book_data.csv  (60 rows)

=============================================
📊  ANALYSIS SUMMARY
=============================================
  Total books scraped  : 60
  Average price        : £35.12
  Cheapest book        : £10.32
  Most expensive book  : £54.88
  Books in stock       : 54
  Books out of stock   : 6
  Average rating       : 3.0 / 5
=============================================

⭐  Rating Distribution:
1    10
2    14
3    12
4    13
5    11

✅  Scraping complete!
```

---

## 🚀 What's Next

- [ ] Scrape all 50 pages (not just 3)
- [ ] Add genre/category extraction
- [ ] Store data in SQLite database
- [ ] Schedule with `cron` or `schedule` library
- [ ] Build a Power BI dashboard from the CSV

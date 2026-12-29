# web-scraper

A small placeholder scraper that collects data into a pandas DataFrame.
It targets [books.toscrape.com](https://books.toscrape.com/), a practice site.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
python scraper.py              # saves books.csv
```

```python
from scraper import scrape
df = scrape(max_pages=5)
```

## Output columns

`title`, `price_gbp`, `rating` (1-5), `in_stock`, `url`

## Tests

```bash
pip install pytest
python -m pytest
```

## Adapting it

Change `START_URL`, the selectors in `parse_page`, the next-page selector and the
`rating` mapping. Check the target site's terms and `robots.txt` first.

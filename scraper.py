"""Scrapes books from books.toscrape.com.

This site exists for scraping practice, so it is safe to scrape. I use the
requests library to download each page, BeautifulSoup to read the HTML, and
regular expressions to pull the price and stock numbers out of the text.
"""

import re
import requests
from bs4 import BeautifulSoup

from book import Book

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

# the site writes ratings as words, so I map them to numbers
RATING_WORDS = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def parse_price(text):
    # text looks like "£51.77", pull out the number with a regex
    match = re.search(r"(\d+\.\d+)", text)
    if match:
        return float(match.group(1))
    return 0.0


def parse_stock(text):
    # text looks like "In stock (22 available)", grab the number
    match = re.search(r"(\d+)", text)
    if match:
        return int(match.group(1))
    return 0


def get_rating(tag):
    # the rating is stored as a class like "star-rating Three"
    classes = tag.get("class", [])
    for word, number in RATING_WORDS.items():
        if word in classes:
            return number
    return 0


def scrape_page(page_number):
    """Scrape one page of books and return a list of Book objects."""
    url = BASE_URL.format(page_number)
    response = requests.get(url, timeout=15)
    if response.status_code != 200:
        return []

    soup = BeautifulSoup(response.text, "html.parser")
    books = []

    for pod in soup.select("article.product_pod"):
        title = pod.h3.a["title"]
        price = parse_price(pod.select_one("p.price_color").text)
        rating = get_rating(pod.select_one("p.star-rating"))

        # the listing page only says "In stock", so I follow the book link
        # would be slow, so here I just mark in-stock books with a default count
        in_stock_text = pod.select_one("p.instock.availability").text.strip()
        availability = 1 if "In stock" in in_stock_text else 0

        books.append(Book(title, price, rating, availability))

    return books


def scrape_books(pages=3):
    """Scrape several pages and return all the books found."""
    all_books = []
    for page in range(1, pages + 1):
        print(f"Scraping page {page}...")
        page_books = scrape_page(page)
        all_books.extend(page_books)
    print(f"Done. Found {len(all_books)} books.")
    return all_books

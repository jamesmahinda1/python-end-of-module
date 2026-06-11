# BookVault

A command line app that scrapes books from the web, saves them to a database, and lets me search and export them. This is my Python course capstone, so I tried to use a bit of everything I learned: scraping, regular expressions, files, classes, a database, and tests.

## What it does

1. Scrapes books from books.toscrape.com (a website made for scraping practice)
2. Saves each book (title, price, rating, stock) into a SQLite database
3. Lets me search books by title, list the cheapest ones, and see some stats
4. Exports the books to a text file

## How to run it

Install the two libraries first:

```
pip install -r requirements.txt
```

Then run the app:

```
python main.py
```

Pick an option from the menu. Start with option 1 to scrape some books, then try the others.

## Running the tests

```
python -m unittest
```

## Files

- `book.py` - the Book class
- `scraper.py` - downloads pages and reads the book details with BeautifulSoup and regex
- `database.py` - the Database class, saves and reads books with SQLite
- `main.py` - the menu that ties it all together
- `test_bookvault.py` - the tests

## What I used from the course

- Python basics: variables, loops, conditionals, functions (the menu in main.py)
- Data types: strings, lists, dictionaries, sets, and writing to a file
- Web services: requests, BeautifulSoup, and regular expressions in scraper.py
- Advanced: object oriented programming (Book and Database classes), a SQLite database, and unittest tests

## Author

James Mahinda

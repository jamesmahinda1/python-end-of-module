"""Tests for BookVault.

I use Python's built-in unittest to check the Book class, the scraper's
parsing helpers, and the database. Run with: python -m unittest
"""

import os
import unittest

from book import Book
from database import Database
from scraper import parse_price, parse_stock, get_rating
from bs4 import BeautifulSoup


class TestBook(unittest.TestCase):
    def setUp(self):
        self.book = Book("Test Title", 15.0, 4, 3)

    def test_in_stock(self):
        self.assertTrue(self.book.is_in_stock())

    def test_out_of_stock(self):
        empty = Book("Empty", 10.0, 2, 0)
        self.assertFalse(empty.is_in_stock())

    def test_is_cheap(self):
        self.assertTrue(self.book.is_cheap())
        expensive = Book("Pricey", 50.0, 5, 1)
        self.assertFalse(expensive.is_cheap())

    def test_to_row(self):
        self.assertEqual(self.book.to_row(), ("Test Title", 15.0, 4, 3))


class TestScraperParsing(unittest.TestCase):
    def test_parse_price(self):
        self.assertEqual(parse_price("£51.77"), 51.77)
        self.assertEqual(parse_price("no price"), 0.0)

    def test_parse_stock(self):
        self.assertEqual(parse_stock("In stock (22 available)"), 22)
        self.assertEqual(parse_stock("In stock"), 0)

    def test_get_rating(self):
        html = '<p class="star-rating Three"></p>'
        tag = BeautifulSoup(html, "html.parser").p
        self.assertEqual(get_rating(tag), 3)


class TestDatabase(unittest.TestCase):
    def setUp(self):
        # use a temporary test database so the real one is untouched
        self.db = Database(path="data/test_books.db")
        self.db.clear()

    def tearDown(self):
        self.db.close()
        if os.path.exists("data/test_books.db"):
            os.remove("data/test_books.db")

    def test_add_and_count(self):
        self.db.add_book(Book("One", 10.0, 3, 1))
        self.db.add_book(Book("Two", 20.0, 4, 1))
        self.assertEqual(self.db.count(), 2)

    def test_search(self):
        self.db.add_book(Book("Python Basics", 12.0, 5, 1))
        self.db.add_book(Book("Cooking", 8.0, 3, 1))
        results = self.db.search("Python")
        self.assertEqual(len(results), 1)
        self.assertEqual(results[0].title, "Python Basics")

    def test_cheapest(self):
        self.db.add_book(Book("Cheap", 5.0, 2, 1))
        self.db.add_book(Book("Mid", 25.0, 3, 1))
        cheapest = self.db.cheapest(limit=1)
        self.assertEqual(cheapest[0].title, "Cheap")


if __name__ == "__main__":
    unittest.main()

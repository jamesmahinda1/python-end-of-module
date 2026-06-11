"""Handles saving and reading books from a SQLite database."""

import sqlite3

from book import Book


class Database:
    def __init__(self, path="data/books.db"):
        self.path = path
        self.connection = sqlite3.connect(self.path)
        self.create_table()

    def create_table(self):
        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS books (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT,
                price REAL,
                rating INTEGER,
                availability INTEGER
            )
            """
        )
        self.connection.commit()

    def clear(self):
        self.connection.execute("DELETE FROM books")
        self.connection.commit()

    def add_book(self, book):
        self.connection.execute(
            "INSERT INTO books (title, price, rating, availability) VALUES (?, ?, ?, ?)",
            book.to_row(),
        )
        self.connection.commit()

    def add_many(self, books):
        for book in books:
            self.add_book(book)

    def count(self):
        cursor = self.connection.execute("SELECT COUNT(*) FROM books")
        return cursor.fetchone()[0]

    def search(self, keyword):
        # find books whose title contains the keyword
        cursor = self.connection.execute(
            "SELECT title, price, rating, availability FROM books WHERE title LIKE ?",
            ("%" + keyword + "%",),
        )
        return [Book(*row) for row in cursor.fetchall()]

    def cheapest(self, limit=10):
        cursor = self.connection.execute(
            "SELECT title, price, rating, availability FROM books ORDER BY price ASC LIMIT ?",
            (limit,),
        )
        return [Book(*row) for row in cursor.fetchall()]

    def all_books(self):
        cursor = self.connection.execute(
            "SELECT title, price, rating, availability FROM books"
        )
        return [Book(*row) for row in cursor.fetchall()]

    def close(self):
        self.connection.close()

"""The Book class. Holds the details of one book."""


class Book:
    def __init__(self, title, price, rating, availability):
        self.title = title
        self.price = price
        self.rating = rating
        self.availability = availability

    def is_in_stock(self):
        return self.availability > 0

    def is_cheap(self, limit=20.0):
        # a book counts as cheap if it costs less than the limit
        return self.price < limit

    def to_row(self):
        # turn the book into a tuple ready for the database
        return (self.title, self.price, self.rating, self.availability)

    def __str__(self):
        stock = "in stock" if self.is_in_stock() else "out of stock"
        return f"{self.title} | GBP {self.price:.2f} | {self.rating} stars | {stock}"

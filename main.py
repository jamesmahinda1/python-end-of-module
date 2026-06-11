"""BookVault command line app.

Run this file to scrape books, save them to the database, search them,
and export them to a text file. This ties together the scraper, the
database, and the Book class.
"""

from scraper import scrape_books
from database import Database


def export_to_file(books, filename="data/export.txt"):
    # write the given books to a text file
    with open(filename, "w", encoding="utf-8") as f:
        for book in books:
            f.write(str(book) + "\n")
    print(f"Saved {len(books)} books to {filename}")


def print_books(books):
    if not books:
        print("No books found.")
        return
    for book in books:
        print(" -", book)


def show_stats(db):
    books = db.all_books()
    if not books:
        print("No books in the database yet. Scrape some first.")
        return

    total = len(books)
    # use a set to count how many unique ratings appear
    ratings = {book.rating for book in books}
    cheap = [book for book in books if book.is_cheap()]
    average_price = sum(book.price for book in books) / total

    print(f"Total books: {total}")
    print(f"Average price: GBP {average_price:.2f}")
    print(f"Cheap books (under GBP 20): {len(cheap)}")
    print(f"Different rating levels seen: {sorted(ratings)}")


def menu():
    print("\n===== BookVault =====")
    print("1. Scrape books from the web")
    print("2. Show all books")
    print("3. Search by title")
    print("4. Show cheapest books")
    print("5. Show stats")
    print("6. Export all books to a file")
    print("7. Quit")


def main():
    db = Database()

    while True:
        menu()
        choice = input("Choose an option (1-7): ").strip()

        if choice == "1":
            pages = input("How many pages to scrape? (1-5): ").strip()
            pages = int(pages) if pages.isdigit() else 1
            books = scrape_books(pages)
            db.clear()
            db.add_many(books)
            print(f"Saved {db.count()} books to the database.")

        elif choice == "2":
            print_books(db.all_books())

        elif choice == "3":
            keyword = input("Enter a word to search for: ").strip()
            print_books(db.search(keyword))

        elif choice == "4":
            print_books(db.cheapest())

        elif choice == "5":
            show_stats(db)

        elif choice == "6":
            export_to_file(db.all_books())

        elif choice == "7":
            print("Goodbye.")
            db.close()
            break

        else:
            print("That is not a valid option, try again.")


if __name__ == "__main__":
    main()

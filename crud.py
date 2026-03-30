import json
import os

DATA_FILE = os.path.join("data", "books.json")


def read_books():
    """
    Reads all books from JSON file.

    Returns:
        list: List of books
    """
    if not os.path.isfile(DATA_FILE):
        return []

    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_books(books):
    """
    Writes all books to JSON file.
    """
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(books, file, indent=2)


def create_book(book_data):
    """
    Adds a new book.

    Validates unique ID.
    """
    books = read_books()

    for book in books:
        if book["id"] == book_data["id"]:
            print("Error: Book ID already exists.")
            return False

    books.append(book_data)
    save_books(books)
    return True


def find_book_by_id(book_id):
    books = read_books()

    for book in books:
        if book["id"] == book_id:
            return book

    return None


def find_book_by_title(title):
    books = read_books()
    return [b for b in books if b["title"].lower() == title.lower()]


def find_book_by_author(author):
    books = read_books()
    return [b for b in books if b["author"].lower() == author.lower()]


def lend_book(book_id):
    books = read_books()

    for book in books:
        if book["id"] == book_id:
            if book["status"] == "borrowed":
                print("Book already borrowed.")
                return False
            book["status"] = "borrowed"
            save_books(books)
            return True

    return False


def return_book(book_id):
    books = read_books()

    for book in books:
        if book["id"] == book_id:
            book["status"] = "available"
            save_books(books)
            return True

    return False


def delete_book(book_id):
    books = read_books()

    for book in books:
        if book["id"] == book_id:
            if book["status"] != "available":
                print("Cannot delete a borrowed book.")
                return False

    new_books = [b for b in books if b["id"] != book_id]

    if len(new_books) != len(books):
        save_books(new_books)
        return True

    return False


def list_available_books():
    books = read_books()

    available = [b for b in books if b["status"] == "available"]

    if not available:
        print("No available books.")
        return

    print("\nAVAILABLE BOOKS:")
    for b in available:
        print(f"{b['id']} | {b['title']} | {b['author']} | {b['genre']}")

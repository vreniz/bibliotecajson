from crud import *
import re


def show_menu():
    print("\n--- LIBRARY SYSTEM ---")
    print("1. Add Book")
    print("2. List Books")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. Return Book")
    print("6. Delete Book")
    print("7. Show Available Books")
    print("8. Exit")


def read_positive_int(message):
    while True:
        try:
            value = int(input(message))
            if value <= 0:
                print("Must be a positive integer.")
            else:
                return value
        except ValueError:
            print("Invalid input. Must be an integer.")


def read_text(message):
    while True:
        text = input(message).strip()

        if not text:
            print("Field cannot be empty.")
            continue

        if text.isdigit():
            print("Cannot contain only numbers.")
            continue

        valid = True
        for c in text:
            if not (c.isalpha() or c.isdigit() or c.isspace()):
                valid = False
                break

        if not valid:
            print("Invalid format. Only letters, numbers, and spaces.")
            continue

        return text


def get_book_data():
    return {
        "id": read_positive_int("Book ID: "),
        "title": read_text("Title: "),
        "author": read_text("Author: "),
        "genre": read_text("Genre: "),
        "status": "available",
    }


if __name__ == "__main__":
    while True:
        show_menu()
        option = input("Choose option: ")

        if option == "1":
            if create_book(get_book_data()):
                print("Book added.")

        elif option == "2":
            books = read_books()
            for b in books:
                print(b)

        elif option == "3":
            mode = input("(1) ID (2) Title (3) Author: ")

            if mode == "1":
                print(find_book_by_id(int(input("ID: "))) or "Not found")
            elif mode == "2":
                print(find_book_by_title(input("Title: ")) or "Not found")
            else:
                print(find_book_by_author(input("Author: ")) or "Not found")

        elif option == "4":
            print("Borrowed." if lend_book(int(input("ID: "))) else "Error")

        elif option == "5":
            print("Returned." if return_book(int(input("ID: "))) else "Error")

        elif option == "6":
            print("Deleted." if delete_book(int(input("ID: "))) else "Error")

        elif option == "7":
            list_available_books()

        elif option == "8":
            break

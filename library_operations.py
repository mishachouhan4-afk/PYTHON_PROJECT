# library_operations.py
# All library logic lives here

books = []
issued_books = {}  # {book_name: student_name}


def add_book():
    name = input("  Enter book name: ")
    author = input("  Enter author name: ")
    books.append({"name": name, "author": author})
    print(f"  '{name}' added successfully.\n")


def show_books():
    print("\n  --- All Books ---")
    if not books:
        print("  No books available.")
    else:
        for i, book in enumerate(books, 1):
            status = "(Issued)" if book["name"] in issued_books else "(Available)"
            print(f"  {i}. {book['name']} by {book['author']}  {status}")
    print()


def issue_book():
    show_books()
    name = input("  Enter book name to issue: ")
    student = input("  Enter student name: ")

    for book in books:
        if book["name"].lower() == name.lower():
            if book["name"] in issued_books:
                print(f"  Sorry, '{name}' is already issued to {issued_books[book['name']]}.\n")
            else:
                issued_books[book["name"]] = student
                print(f"  '{book['name']}' issued to {student} successfully.\n")
            return

    print("  Book not found.\n")


def return_book():
    name = input("  Enter book name to return: ")

    for book_name, student in issued_books.items():
        if book_name.lower() == name.lower():
            del issued_books[book_name]
            print(f"  '{book_name}' returned successfully.\n")
            return

    print("  This book was not issued or does not exist.\n")

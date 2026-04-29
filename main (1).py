# main.py
# Only menu and routing here — no logic

from library_package import add_book, show_books, issue_book, return_book

print("\n  Welcome to PyLibrary System")

while True:
    print("  1. Add Book")
    print("  2. Show Books")
    print("  3. Issue Book")
    print("  4. Return Book")
    print("  5. Exit")

    choice = input("\n  Enter choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        show_books()
    elif choice == "3":
        issue_book()
    elif choice == "4":
        return_book()
    elif choice == "5":
        print("\n  Goodbye!\n")
        break
    else:
        print("  Invalid choice. Try again.\n")

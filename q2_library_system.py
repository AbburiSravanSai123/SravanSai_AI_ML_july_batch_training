# Library System

def add_book(catalog, book_id, title, author, year):
    catalog[book_id] = (title, author, year)


def borrow_book(catalog, borrowed_books, book_id):
    if book_id in catalog:
        if book_id not in borrowed_books:
            borrowed_books.append(book_id)
            print("Book", book_id, "borrowed.")
        else:
            print("Book already borrowed.")
    else:
        print("Book not found.")


def return_book(borrowed_books, book_id):
    if book_id in borrowed_books:
        borrowed_books.remove(book_id)
        print("Book", book_id, "returned.")
    else:
        print("This book was not borrowed.")


def register_member(members, member_id):
    members.add(member_id)   # duplicates are ignored automatically


def show_available(catalog, borrowed_books):
    print("\nAvailable Books:")
    
    for book_id in catalog:
        if book_id not in borrowed_books:
            title, author, year = catalog[book_id]
            print(book_id, "-", title, "|", author, "|", year)


def main():
    catalog = {}
    borrowed_books = []
    members = set()

    # Adding books
    add_book(catalog, 1, "Python Basics", "John Smith", 2020)
    add_book(catalog, 2, "Data Structures", "Alice Brown", 2019)
    add_book(catalog, 3, "DBMS Concepts", "Robert King", 2021)
    add_book(catalog, 4, "Machine Learning", "Andrew Lee", 2022)

    # Registering members
    register_member(members, 101)
    register_member(members, 102)
    register_member(members, 103)
    register_member(members, 102)  # duplicate

    print("Members:", members)

    # Borrow books
    borrow_book(catalog, borrowed_books, 1)
    borrow_book(catalog, borrowed_books, 3)

    print("Borrowed Books:", borrowed_books)

    # Return one book
    return_book(borrowed_books, 1)

    print("Borrowed Books after return:", borrowed_books)

    # Show available books
    show_available(catalog, borrowed_books)


main()
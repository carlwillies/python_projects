class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.is_borrowed = False

    def __str__(self):
        status = "Borrowed" if self.is_borrowed else "Available"
        return f"{self.book_id} | {self.title} by {self.author} - {status}"


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        if not book.is_borrowed:
            book.is_borrowed = True
            self.borrowed_books.append(book)
            print(f"{self.name} borrowed '{book.title}'")
        else:
            print(f"'{book.title}' is already borrowed.")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.is_borrowed = False
            self.borrowed_books.remove(book)
            print(f"{self.name} returned '{book.title}'")
        else:
            print(f"{self.name} does not have '{book.title}'")


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book added: {book.title}")

    def remove_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                if not book.is_borrowed:
                    self.books.remove(book)
                    print(f"Book removed: {book.title}")
                else:
                    print("Cannot remove a borrowed book.")
                return
        print("Book not found.")

    def register_member(self, member):
        self.members.append(member)
        print(f"Member registered: {member.name}")

    def list_books(self):
        print("\n--- Library Books ---")
        for book in self.books:
            print(book)
        print("---------------------\n")

    def find_book(self, book_id):
        for book in self.books:
            if book.book_id == book_id:
                return book
        return None


# -------------- Usage Example ----------------
library = Library()

# Adding Books
library.add_book(Book(1, "1984", "George Orwell"))
library.add_book(Book(2, "To Kill a Mockingbird", "Harper Lee"))
library.add_book(Book(3, "The Great Gatsby", "F. Scott Fitzgerald"))

# Registering Members
john = Member(101, "John Doe")
library.register_member(john)

# Listing Books
library.list_books()

# Borrowing a Book
book = library.find_book(1)
john.borrow_book(book)

# Trying to borrow borrowed book
john.borrow_book(book)

# Returning Book
john.return_book(book)

# Remove book
library.remove_book(3)

library.list_books()

from book import Book
from reader import Reader
from datetime import date

# Single instance of Library for all GUI files
class Library:
    def __init__(self):
        self.books = {}      # book_id -> Book object
        self.readers = {}    # reader_id -> Reader object
        self.loans = []      # active loans

    # ----------------------
    # BOOK MANAGEMENT
    # ----------------------
    def add_book(self, book: Book):
        if book.book_id in self.books:
            return False
        self.books[book.book_id] = book
        return True

    def get_book(self, book_id):
        return self.books.get(book_id)

    def list_books(self):
        return list(self.books.values())

    # ----------------------
    # READER MANAGEMENT
    # ----------------------
    def add_reader(self, reader: Reader):
        if reader.reader_id in self.readers:
            return False
        self.readers[reader.reader_id] = reader
        return True

    def get_reader(self, reader_id):
        return self.readers.get(reader_id)

    def list_readers(self):
        return list(self.readers.values())

    # ----------------------
    # BORROW / RETURN
    # ----------------------
    def borrow_book(self, book_id, reader_id):
        book = self.get_book(book_id)
        reader = self.get_reader(reader_id)
        if not book or not reader:
            return False, "Book or reader not found"
        if not book.borrow():
            return False, "No copies available"
        reader.borrow_book(book_id)
        self.loans.append({
            "book_id": book_id,
            "reader_id": reader_id,
            "date": str(date.today())
        })
        return True, "Book borrowed successfully"

    def return_book(self, book_id, reader_id):
        book = self.get_book(book_id)
        reader = self.get_reader(reader_id)
        if not book or not reader:
            return False, "Book or reader not found"
        if book.return_book():
            reader.return_book(book_id)
            self.loans = [
                loan for loan in self.loans
                if not (loan["book_id"] == book_id and loan["reader_id"] == reader_id)
            ]
            return True, "Book returned successfully"
        return False, "Return failed"

    # ----------------------
    # STATUS / LOANS
    # ----------------------
    def book_status(self, book_id):
        book = self.get_book(book_id)
        if not book:
            return "Book not found"
        return "Available" if book.available_copies > 0 else "Borrowed"

    def list_borrowed_books(self):
        return self.loans

# Create global library instance
lib = Library()

# ----------------------
# Populate library with sample books
# ----------------------

# Example books
lib.add_book(Book("B1","Python Basics", "John Smith", "book_cat", 2))
lib.add_book(Book("B2","Harry Potter", "J.K. Rowling","book_cat", 1))
lib.add_book(Book("B3","Math Guide", "Alan Turing",   "book_cat", 3))

# Example readers
lib.add_reader(Reader("R1", "Alice","",""))
lib.add_reader(Reader("R2", "Bob","",""))
lib.add_reader(Reader("R3", "Charlie","",""))

# Make some readers borrow some books
lib.borrow_book("B1", "R1")  # Alice borrows Python Basics
lib.borrow_book("B2", "R2")  # Bob borrows Harry Potter
lib = Library()

# ----------------------
# Add books (with images) and readers
# ----------------------
from book import Book
from reader import Reader

# Add books with img_url
lib.add_book(Book(
    book_id="B1",
    title="Python Basics",
    author="John Smith",
    category="Programming",
    total_copies=2,
    img_url="images/python_basics.jpg"
))

lib.add_book(Book(
    book_id="B2",
    title="Harry Potter",
    author="J.K. Rowling",
    category="Fantasy",
    total_copies=1,
    img_url="images/harry_potter.jpg"
))

# Add some readers
lib.add_reader(Reader("R1", "Alice","",""))
lib.add_reader(Reader("R2", "Bob","",""))

# Optionally, pre-borrow some books for testing
lib.borrow_book("B1", "R1")  # Alice borrows Python Basics
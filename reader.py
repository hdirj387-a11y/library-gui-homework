class Reader:
    def __init__(self, reader_id, name, group, phone=""):
        self.reader_id = reader_id
        self.name = name
        self.group = group
        self.phone = phone
        self.borrowed_books = []

    def borrow_book(self, book_id):
        self.borrowed_books.append(book_id)

    def return_book(self, book_id):
        if book_id in self.borrowed_books:
            self.borrowed_books.remove(book_id)

    def __str__(self):
        return f"{self.reader_id} — {self.name} ({self.group})"
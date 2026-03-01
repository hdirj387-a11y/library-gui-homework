class Book:
    def __init__(self, book_id, title, author, category, total_copies, img_url=""):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.total_copies = total_copies
        self.available_copies = total_copies
        self.img_url = img_url  # URL or file path to the book image

    def borrow(self):
        if self.available_copies > 0:
            self.available_copies -= 1
            return True
        return False

    def return_book(self):
        if self.available_copies < self.total_copies:
            self.available_copies += 1
            return True
        return False

    def __str__(self):
        return f"{self.book_id} — {self.title} by {self.author} ({self.available_copies}/{self.total_copies})"
    
import tkinter as tk
from gui.add_book import add_book_window
from gui.add_reader import add_reader_window
from gui.borrow_book import borrow_book_window
from gui.return_book import return_book_window
from gui.book_status import status_window
from gui.view_loans import view_loans_window

def run_app():
    root = tk.Tk()
    root.title("Library Management System")
    root.geometry("400x400")

    tk.Label(root, text="Library Management", font=("Arial", 18)).pack(pady=20)

    tk.Button(root, text="Add Book", width=20, command=lambda: add_book_window(root)).pack(pady=5)
    tk.Button(root, text="Register Reader", width=20, command=lambda: add_reader_window(root)).pack(pady=5)
    tk.Button(root, text="Borrow Book", width=20, command=lambda: borrow_book_window(root)).pack(pady=5)
    tk.Button(root, text="Return Book", width=20, command=lambda: return_book_window(root)).pack(pady=5)
    tk.Button(root, text="Book Status", width=20, command=lambda: status_window(root)).pack(pady=5)
    tk.Button(root, text="View Borrowed Books", width=20, command=lambda: view_loans_window(root)).pack(pady=5)

    root.mainloop()
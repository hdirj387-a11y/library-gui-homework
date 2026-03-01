import tkinter as tk
from tkinter import simpledialog, messagebox
from library import lib

def status_window(parent):
    book_id = simpledialog.askstring("Book Status", "Enter Book ID", parent=parent)
    if book_id:
        status = lib.book_status(book_id)
        messagebox.showinfo("Status", f"Book {book_id} is {status}")
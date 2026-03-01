import tkinter as tk
from tkinter import messagebox, ttk
from library import lib

def borrow_book_window(parent):
    win = tk.Toplevel(parent)
    win.title("Borrow Book")

    tk.Label(win, text="Select Reader").grid(row=0, column=0)
    tk.Label(win, text="Select Book").grid(row=1, column=0)

    # Dropdown for Reader Names
    reader_names = [reader.name for reader in lib.readers.values()]
    reader_combo = ttk.Combobox(win, values=reader_names, state="readonly")
    reader_combo.grid(row=0, column=1)

    # Dropdown for Available Book Titles
    available_books = [book.title for book in lib.books.values() if book.available_copies > 0]
    book_combo = ttk.Combobox(win, values=available_books, state="readonly")
    book_combo.grid(row=1, column=1)

    # Map names/titles back to IDs for borrowing
    name_to_reader_id = {reader.name: reader.reader_id for reader in lib.readers.values()}
    title_to_book_id = {book.title: book.book_id for book in lib.books.values() if book.available_copies > 0}

    def borrow():
        reader_name = reader_combo.get()
        book_title = book_combo.get()
        if not reader_name or not book_title:
            messagebox.showerror("Error", "Please select both Reader and Book")
            return

        reader_id = name_to_reader_id.get(reader_name)
        book_id = title_to_book_id.get(book_title)

        success, msg = lib.borrow_book(book_id, reader_id)
        if success:
            messagebox.showinfo("Success", msg)
            win.destroy()
        else:
            messagebox.showerror("Error", msg)

    tk.Button(win, text="Borrow", command=borrow).grid(row=2, column=0, columnspan=2, pady=10)
import tkinter as tk
from tkinter import messagebox
from library import lib
from book import Book

def add_book_window(parent):
    win = tk.Toplevel(parent)
    win.title("Add Book")

    labels = ["Book ID", "Title", "Author", "Category", "Total Copies"]
    entries = []

    for i, text in enumerate(labels):
        tk.Label(win, text=text).grid(row=i, column=0)
        e = tk.Entry(win)
        e.grid(row=i, column=1)
        entries.append(e)

    def save_book():
        try:
            book = Book(
                entries[0].get(),
                entries[1].get(),
                entries[2].get(),
                entries[3].get(),
                int(entries[4].get())
            )
            if lib.add_book(book):
                messagebox.showinfo("Success", "Book added successfully")
                win.destroy()
            else:
                messagebox.showerror("Error", "Book ID already exists")
        except ValueError:
            messagebox.showerror("Error", "Total copies must be a number")

    tk.Button(win, text="Add Book", command=save_book).grid(row=5, column=0, columnspan=2, pady=10)
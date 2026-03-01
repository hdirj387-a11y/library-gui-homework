import tkinter as tk
from tkinter import messagebox
from library import lib


def borrow_book_window(parent):
    win = tk.Toplevel(parent)
    win.title("Borrow Book")

    tk.Label(win, text="Reader ID").grid(row=0, column=0)
    tk.Label(win, text="Book ID").grid(row=1, column=0)

    e1 = tk.Entry(win)
    e2 = tk.Entry(win)
    e1.grid(row=0, column=1)
    e2.grid(row=1, column=1)

    # -------------------------
    # Borrow Function
    # -------------------------
    def borrow():
        success, msg = lib.borrow_book(e2.get(), e1.get())
        if success:
            messagebox.showinfo("Success", msg)
            win.destroy()
        else:
            messagebox.showerror("Error", msg)

    # -------------------------
    # Show Books + Borrowers
    # -------------------------
    def show_books_and_readers():
        list_win = tk.Toplevel(win)
        list_win.title("Books & Borrowers Status")

        text = tk.Text(list_win, width=60, height=25)
        text.pack(padx=10, pady=10)

        if not lib.books:
            text.insert(tk.END, "No books in system.\n")
            return

        for book in lib.books:
            if book.available:
                text.insert(tk.END, f"{book.book_id} | {book.title} | Available\n")
            else:
                # find which reader has borrowed it
                borrower_name = None
                for reader in lib.readers.values():
                    if book in reader.borrowed_books:
                        borrower_name = reader.name
                        break
                text.insert(
                    tk.END,
                    f"{book.book_id} | {book.title} | Borrowed by {borrower_name}\n"
                )

        # Summary
        total_books = len(lib.books)
        total_readers = len(lib.readers)
        text.insert(tk.END, "\n" + "-"*50 + "\n")
        text.insert(text.END, f"Total books: {total_books}\n")
        text.insert(text.END, f"Total readers: {total_readers}\n")

    # -------------------------
    # Buttons
    # -------------------------
    tk.Button(win, text="Borrow", command=borrow)\
        .grid(row=2, column=0, columnspan=2, pady=10)

    tk.Button(win, text="Show Books & Borrowers", command=show_books_and_readers)\
        .grid(row=3, column=0, columnspan=2, pady=5)
import tkinter as tk
from tkinter import messagebox
from library import lib

def return_book_window(parent):
    win = tk.Toplevel(parent)
    win.title("Return Book")

    tk.Label(win, text="Reader ID").grid(row=0, column=0)
    tk.Label(win, text="Book ID").grid(row=1, column=0)

    e1 = tk.Entry(win)
    e2 = tk.Entry(win)
    e1.grid(row=0, column=1)
    e2.grid(row=1, column=1)

    def return_book():
        success, msg = lib.return_book(e2.get(), e1.get())
        if success:
            messagebox.showinfo("Success", msg)
            win.destroy()
        else:
            messagebox.showerror("Error", msg)

    tk.Button(win, text="Return", command=return_book).grid(row=2, column=0, columnspan=2, pady=10)
import tkinter as tk
from tkinter import messagebox
from library import lib
from reader import Reader

def add_reader_window(parent):
    win = tk.Toplevel(parent)
    win.title("Register Reader")

    labels = ["Reader ID", "Name", "Group", "Phone"]
    entries = []

    for i, text in enumerate(labels):
        tk.Label(win, text=text).grid(row=i, column=0)
        e = tk.Entry(win)
        e.grid(row=i, column=1)
        entries.append(e)

    def save_reader():
        reader = Reader(entries[0].get(), entries[1].get(), entries[2].get(), entries[3].get())
        if lib.add_reader(reader):
            messagebox.showinfo("Success", "Reader added successfully")
            win.destroy()
        else:
            messagebox.showerror("Error", "Reader ID already exists")

    tk.Button(win, text="Add Reader", command=save_reader).grid(row=4, column=0, columnspan=2, pady=10)
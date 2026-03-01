import tkinter as tk
from PIL import Image, ImageTk
from library import lib

def view_loans_window(parent):
    win = tk.Toplevel(parent)
    win.title("Borrowed Books")
    win.geometry("400x400")  # set window size

    loans = lib.list_borrowed_books()
    if not loans:
        tk.Label(win, text="No books are currently borrowed.").pack(padx=10, pady=10)
        return

    # Scrollable frame
    container = tk.Frame(win)
    canvas = tk.Canvas(container, width=380, height=380)
    scrollbar = tk.Scrollbar(container, orient="vertical", command=canvas.yview)
    scrollable_frame = tk.Frame(canvas)

    scrollable_frame.bind(
        "<Configure>",
        lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
    )

    canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
    canvas.configure(yscrollcommand=scrollbar.set)

    container.pack(fill="both", expand=True)
    canvas.pack(side="left", fill="both", expand=True)
    scrollbar.pack(side="right", fill="y")

    # Keep references to images
    images = []

    for loan in loans:
        book = lib.get_book(loan["book_id"])
        reader = lib.get_reader(loan["reader_id"])
        book_title = book.title if book else "Unknown Book"
        reader_name = reader.name if reader else "Unknown Reader"
        date_borrowed = loan["date"]

        # Frame for each loan
        lf = tk.Frame(scrollable_frame, pady=5)
        lf.pack(fill="x")

        # Book image
        if book and getattr(book, "img_url", ""):
            try:
                img = Image.open(book.img_url)
                # Resize width=50px, maintain aspect ratio
                w_percent = 50 / float(img.size[0])
                h_size = int(float(img.size[1]) * w_percent)
                img = img.resize((50, h_size), Image.Resampling.LANCZOS)
                photo = ImageTk.PhotoImage(img)
                images.append(photo)  # keep reference

                img_label = tk.Label(lf, image=photo)
                img_label.image = photo
                img_label.pack(side="left", padx=5)
            except Exception as e:
                print(f"Failed to load image for {book_title}: {e}")

        # Text next to image
        tk.Label(lf, text=f"{book_title} — Borrowed by {reader_name} on {date_borrowed}", justify="left").pack(side="left", padx=10)
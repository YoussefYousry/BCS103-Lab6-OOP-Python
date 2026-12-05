class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def borrow(self, title):
        for book in self.books:
            if book.title == title:
                if book.available:
                    book.available = False
                    print(f"Borrowed: {title}")
                else:
                    print(f"Not available: {title}")
                return
        print(f"Book not found: {title}")

    def show_books(self):
        for book in self.books:
            status = "Available" if book.available else "Borrowed"
            print(f"{book.title} by {book.author} - {status}")


library = Library()
library.add_book(Book("Python Basics", "Ahmed"))
library.add_book(Book("Networks 101", "Laila"))
library.add_book(Book("Data Structures", "Omar"))

while True:
    title = input("Enter a title to borrow (done to stop): ").strip()
    if title.lower() == "done":
        break
    library.borrow(title)

library.show_books()

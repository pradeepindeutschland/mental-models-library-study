class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_available = True


class User:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []


class Loan:
    def __init__(self, book, user):
        self.book = book
        self.user = user


class Library:
    def __init__(self):
        self.books = []
        self.users = []

    def add_book(self, book):
        self.books.append(book)

    def register_user(self, user):
        self.users.append(user)

    def borrow_book(self, book, user):
        if book.is_available:
            book.is_available = False
            user.borrowed_books.append(book)
            return Loan(book, user)
        return None

    def return_book(self, book, user):
        if book in user.borrowed_books:
            book.is_available = True
            user.borrowed_books.remove(book)

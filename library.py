from book import Book
from member import Member


class Library:
    total_books = 0
    total_members = 0

    def __init__(self):
        # Composition: Library contains Book and Member objects.
        self.books = []
        self.members = []

    @classmethod
    def get_statistics(cls):
        return cls.total_books, cls.total_members

    @staticmethod
    def validate_text(value, field_name):
        if not value.strip():
            raise ValueError(f"{field_name} cannot be empty.")
        return value.strip()

    def add_book(self, title, author, isbn):
        title = self.validate_text(title, "Book title")
        author = self.validate_text(author, "Author name")
        isbn = self.validate_text(isbn, "ISBN")

        if any(book.isbn.lower() == isbn.lower() for book in self.books):
            raise ValueError("ISBN already exists.")

        self.books.append(Book(title, author, isbn))
        Library.total_books += 1

    def register_member(self, member_id, name, age):
        member_id = self.validate_text(member_id, "Member ID")
        name = self.validate_text(name, "Name")

        if any(member.member_id.lower() == member_id.lower() for member in self.members):
            raise ValueError("Member ID already exists.")

        if age <= 0:
            raise ValueError("Age must be greater than 0.")

        self.members.append(Member(member_id, name, age))
        Library.total_members += 1

    def find_book(self, isbn):
        return next((book for book in self.books if book.isbn.lower() == isbn.lower()), None)

    def find_member(self, member_id):
        return next((member for member in self.members
                     if member.member_id.lower() == member_id.lower()), None)

    def borrow_book(self, member_id, isbn):
        member = self.find_member(member_id)
        if not member:
            raise ValueError("Member not found.")

        book = self.find_book(isbn)
        if not book:
            raise ValueError("Book not found.")

        if not book.available:
            raise ValueError("Sorry! This book is currently unavailable.")

        success, message = member.borrow_book(book)
        if success:
            book.available = False
        return message

    def return_book(self, member_id, isbn):
        member = self.find_member(member_id)
        if not member:
            raise ValueError("Member not found.")

        book = self.find_book(isbn)
        if not book:
            raise ValueError("Book not found.")

        success, message = member.return_book(book)
        if success:
            book.available = True
        return message

    def show_books(self):
        print("\n------------- BOOK LIST -------------")
        if not self.books:
            print("No books available.")
            return

        for book in self.books:
            book.display_book()
            print("-------------------------------------")

    def show_members(self):
        print("\n----------- MEMBER LIST ------------")
        if not self.members:
            print("No members registered.")
            return

        for member in self.members:
            member.display_info()
            print("------------------------------------")

    def search_book(self, title):
        title = title.strip().lower()
        if not title:
            raise ValueError("Search title cannot be empty.")

        matches = [book for book in self.books if title in book.title.lower()]

        if not matches:
            print("Book not found.")
            return

        print("\nBook Found!")
        for book in matches:
            book.display_book()

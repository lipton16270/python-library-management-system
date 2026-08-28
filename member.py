from person import Person


class Member(Person):
    def __init__(self, member_id, name, age):
        super().__init__(name, age)
        self.member_id = member_id
        self.borrowed_books = []

    def borrow_book(self, book):
        if book in self.borrowed_books:
            return False, "A member cannot borrow the same book twice."
        self.borrowed_books.append(book)
        return True, "Book borrowed successfully."

    def return_book(self, book):
        if book not in self.borrowed_books:
            return False, "This book was not borrowed by this member."
        self.borrowed_books.remove(book)
        return True, "Book returned successfully."

    def display_info(self):
        print(f"Member ID : {self.member_id}")
        print(f"Name      : {self.name}")
        print(f"Age       : {self.age}")
        print(f"Borrowed Books : {len(self.borrowed_books)}")

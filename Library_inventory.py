# library.py

class Book:
    def __init__(self, isbn, title, author):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.is_available = True

    def __str__(self):
        status = "Available" if self.is_available else "Not Available"
        return f"{self.title} by {self.author} | ISBN: {self.isbn} | {status}"


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def __str__(self):
        return f"{self.name} (ID: {self.member_id})"


class Library:
    def __init__(self):
        self.books = []
        self.members = []

    # -------------------------------------------------------
    # Add a new book to the library
    # -------------------------------------------------------
    def add_book(self, isbn, title, author):
        for b in self.books:
            if b.isbn == isbn:
                print("Book already exists!")
                return

        new_book = Book(isbn, title, author)
        self.books.append(new_book)
        print(f"Book added: {new_book}")

    # -------------------------------------------------------
    # Register a new library member
    # -------------------------------------------------------
    def register_member(self, member_id, name):
        for m in self.members:
            if m.member_id == member_id:
                print("Member already registered!")
                return

        new_member = Member(member_id, name)
        self.members.append(new_member)
        print(f"Member registered: {new_member}")

    # -------------------------------------------------------
    # Lend a book to a member
    # -------------------------------------------------------
    def lend_book(self, member_id, isbn):
        member = next((m for m in self.members if m.member_id == member_id), None)
        if not member:
            print("Member not found.")
            return

        book = next((b for b in self.books if b.isbn == isbn), None)
        if not book:
            print("Book not found.")
            return

        if not book.is_available:
            print("Book is already issued to someone else.")
            return

        # Lend book
        book.is_available = False
        member.borrowed_books.append(book)
        print(f"Book '{book.title}' issued to {member.name}.")

    # -------------------------------------------------------
    # Return a book from a member
    # -------------------------------------------------------
    def take_return(self, member_id, isbn):
        member = next((m for m in self.members if m.member_id == member_id), None)
        if not member:
            print("Member not found.")
            return

        book = next((b for b in member.borrowed_books if b.isbn == isbn), None)
        if not book:
            print("Book not borrowed by this member.")
            return

        # Return process
        book.is_available = True
        member.borrowed_books.remove(book)
        print(f"Book '{book.title}' returned by {member.name}.")


# -------------------------------------------------------
# Example usage (Remove this section if teacher wants only class code)
# -------------------------------------------------------
if __name__ == "__main__":
    library = Library()

    library.add_book("1001", "Python Basics", "Guido")
    library.add_book("1002", "Data Structures", "Mark")

    library.register_member(1, "Vivek Singh")
    library.register_member(2, "Amit Kumar")

    library.lend_book(1, "1001")
    library.take_return(1, "1001")

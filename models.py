from datetime import datetime, timedelta
import re
import json
from abc import ABC, abstractmethod


class IBook(ABC):
    @abstractmethod
    def add_book(self):
        pass

    @abstractmethod
    def delete_book(self, book_id):
        pass

    @abstractmethod
    def update_book(self, book_id, **kwargs):
        pass

    @abstractmethod
    def show_books(self):
        pass

    @abstractmethod
    def show_book_by_id(self, book_id):
        pass


class Book(IBook):
    count = 0
    book_storage = "book_storage.json"
    id_storage = "id.txt"

    def __init__(self):

        Book.load_id()

        Book.count += 1

        self.__id = Book.count
        self.__title = None
        self.__author = None
        self.__category = None
        self.__language = None
        self.__pages = 0
        self.__rating = 0
        self.__available = True

        Book.save_id(Book.count)

    # =========================
    # Properties
    # =========================

    @property
    def id(self):
        return self.__id

    @property
    def title(self):
        return self.__title

    @title.setter
    def title(self, title):

        if not title.strip():
            raise ValueError("Title cannot be empty.")

        self.__title = title

    @property
    def author(self):
        return self.__author

    @author.setter
    def author(self, author):

        if not author.strip():
            raise ValueError("Author cannot be empty.")

        self.__author = author

    @property
    def category(self):
        return self.__category

    @category.setter
    def category(self, category):
        self.__category = category

    @property
    def language(self):
        return self.__language

    @language.setter
    def language(self, language):

        if not language.strip():
            raise ValueError("Language cannot be empty.")

        self.__language = language

    @property
    def pages(self):
        return self.__pages

    @pages.setter
    def pages(self, pages):

        if not isinstance(pages, int):
            raise TypeError("Pages must be integer.")

        if pages <= 0:
            raise ValueError("Pages must be greater than 0.")

        self.__pages = pages

    @property
    def rating(self):
        return self.__rating

    @rating.setter
    def rating(self, rating):

        if not isinstance(rating, (int, float)):
            raise TypeError("Rating must be number.")

        if not 0 <= rating <= 5:
            raise ValueError("Rating must be between 0 and 5.")

        self.__rating = rating

    @property
    def available(self):
        return self.__available

    @available.setter
    def available(self, state):

        if not isinstance(state, bool):
            raise TypeError("Available must be boolean.")

        self.__available = state

    # =========================
    # JSON Helpers
    # =========================

    @staticmethod
    def load_data():

        try:
            with open(Book.book_storage, "r") as file:
                content = file.read().strip()

                if not content:
                    return []

                return json.loads(content)

        except FileNotFoundError:
            return []

    @staticmethod
    def save_data(data):

        with open(Book.book_storage, "w") as file:
            json.dump(data, file, indent=4)

    # =========================
    # ID Helpers
    # =========================

    @staticmethod
    def load_id():

        try:
            with open(Book.id_storage, "r") as file:
                content = file.read().strip()

                if content:
                    Book.count = int(content)
                else:
                    Book.count = 0

        except FileNotFoundError:
            Book.count = 0

    @staticmethod
    def save_id(book_id):

        with open(Book.id_storage, "w") as file:
            file.write(str(book_id))

    # =========================
    # Convert Object To Dict
    # =========================

    def to_dict(self):

        return {
            "ID": self.id,
            "Title": self.title,
            "Author": self.author,
            "Category": self.category,
            "Language": self.language,
            "Pages": self.pages,
            "Rating": self.rating,
            "Available": self.available,
        }

    @classmethod
    def create(cls, title, author, category, language, pages, rating):
        cls.load_id()
        cls.count += 1

        book = object.__new__(cls)
        book._Book__id = cls.count
        book.title = title
        book.author = author
        book.category = category
        book.language = language
        book.pages = pages
        book.rating = rating
        book.available = True

        cls.save_id(cls.count)

        return book

    @classmethod
    def from_dict(cls, data):
        book = object.__new__(cls)
        book._Book__id = data.get("ID")
        book._Book__title = data.get("Title")
        book._Book__author = data.get("Author")
        book._Book__category = data.get("Category")
        book._Book__language = data.get("Language")
        book._Book__pages = data.get("Pages", 0)
        book._Book__rating = data.get("Rating", 0)
        book._Book__available = data.get("Available", True)
        return book

    # =========================
    # CRUD Operations
    # =========================

    def add_book(self):

        data = Book.load_data()

        data.append(self.to_dict())

        Book.save_data(data)

        print("Book added successfully.")

    @staticmethod
    def delete_book(book_id):

        data = Book.load_data()

        new_data = [book for book in data if book["ID"] != book_id]

        Book.save_data(new_data)

        print("Book deleted successfully.")

    @staticmethod
    def update_book(book_id, **kwargs):

        data = Book.load_data()

        found = False

        for book in data:
            if book["ID"] == book_id:
                found = True

                for key, value in kwargs.items():
                    if key in book:
                        book[key] = value

                break

        if not found:
            print("Book not found.")
            return

        Book.save_data(data)

        print("Book updated successfully.")

    @staticmethod
    def show_books():

        data = Book.load_data()

        if not data:
            print("No books found.")
            return

        for book in data:
            print(f"ID : {book['ID']}")
            print(f"Title : {book['Title']}")
            print(f"Author : {book['Author']}")
            print(f"Category : {book['Category']}")
            print(f"Language : {book['Language']}")
            print(f"Pages : {book['Pages']}")
            print(f"Rating : {book['Rating']}")
            print(f"Available : {book['Available']}")

            print("-" * 30)

    @staticmethod
    def show_book_by_id(book_id):

        data = Book.load_data()

        for book in data:
            if book["ID"] == book_id:
                print(f"ID : {book['ID']}")
                print(f"Title : {book['Title']}")
                print(f"Author : {book['Author']}")
                print(f"Category : {book['Category']}")
                print(f"Language : {book['Language']}")
                print(f"Pages : {book['Pages']}")
                print(f"Rating : {book['Rating']}")
                print(f"Available : {book['Available']}")

                return

        print("Book not found.")


class User:
    count = 0

    def __init__(self):

        User.count += 1

        self.__id = User.count
        self.__name = None
        self.__email = None
        self.__phone = None
        self.__password = None
        self.__created_at = datetime.now().strftime("%Y-%m-%d")

    @classmethod
    def create(cls, name, email, phone, password):
        member = object.__new__(cls)
        member._User__id = User.count + 1
        member.name = name
        member.email = email
        member.phone = phone
        member.password = password
        member._User__created_at = datetime.now().strftime("%Y-%m-%d")
        member.borrowed_books = []
        member.max_allowed_books = 5
        member.fine_balance = 0
        User.count += 1
        return member

    # =========================
    # Properties
    # =========================

    @property
    def id(self):
        return self.__id

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, name):

        if not name.strip():
            raise ValueError("Name cannot be empty.")

        self.__name = name

    @property
    def email(self):
        return self.__email

    @email.setter
    def email(self, email):

        email_format = r"^[\w\.-]+@[\w\.-]+\.\w+$"

        if not re.match(email_format, email):
            raise ValueError("Invalid email.")

        self.__email = email

    @property
    def phone(self):
        return self.__phone

    @phone.setter
    def phone(self, phone):

        phone_format = r"^\+\d{3}7[7831]\d{7}$"

        if not re.match(phone_format, phone):
            raise ValueError("Invalid phone number.")

        self.__phone = phone

    @property
    def password(self):
        return self.__password

    @password.setter
    def password(self, password):

        if len(password) < 8:
            raise ValueError("Password must contain at least 8 characters.")

        has_digit = any(char.isdigit() for char in password)

        has_letter = any(char.isalpha() for char in password)

        has_symbol = any(not char.isalnum() for char in password)

        if not (has_digit and has_letter and has_symbol):
            raise ValueError("Password must contain letters, numbers and symbols.")

        self.__password = password

    @property
    def created_at(self):
        return self.__created_at

    # =========================
    # Authentication
    # =========================

    def login(self, name, password):

        return self.name == name and self.password == password

    def change_password(self, old_password, new_password):

        if self.password != old_password:
            raise ValueError("Incorrect old password.")

        self.password = new_password

        print("Password changed successfully.")

    @classmethod
    def from_dict(cls, data):
        user = object.__new__(cls)
        user._User__id = data.get("ID")
        user._User__name = data.get("Name")
        user._User__email = data.get("Email")
        user._User__phone = data.get("Phone")
        user._User__password = data.get("Password")
        user._User__created_at = data.get("Created_at")
        return user


class Member(User):
    member_storage = "member_storage.json"

    def __init__(self):

        super().__init__()

        self.borrowed_books = []
        self.max_allowed_books = 5
        self.fine_balance = 0

    # =========================
    # JSON Helpers
    # =========================

    @staticmethod
    def load_members():

        try:
            with open(Member.member_storage, "r") as file:
                content = file.read().strip()

                if not content:
                    return []

                return json.loads(content)

        except FileNotFoundError:
            return []

    @staticmethod
    def save_members(data):

        with open(Member.member_storage, "w") as file:
            json.dump(data, file, indent=4)

    # =========================
    # Convert Object To Dict
    # =========================

    def to_dict(self):

        return {
            "ID": self.id,
            "Name": self.name,
            "Email": self.email,
            "Phone": self.phone,
            "Password": self.password,
            "Created_at": self.created_at,
            "Borrowed_books": self.borrowed_books,
            "Max_allowed_books": self.max_allowed_books,
            "Fine_balance": self.fine_balance,
        }

    @classmethod
    def from_dict(cls, data):
        member = object.__new__(cls)
        member._User__id = data.get("ID")
        member._User__name = data.get("Name")
        member._User__email = data.get("Email")
        member._User__phone = data.get("Phone")
        member._User__password = data.get("Password")
        member._User__created_at = data.get("Created_at")
        member.borrowed_books = data.get("Borrowed_books", [])
        member.max_allowed_books = data.get("Max_allowed_books", 5)
        member.fine_balance = data.get("Fine_balance", 0)
        return member

    # =========================
    # CRUD Operations
    # =========================

    def add_member(self):

        data = Member.load_members()

        data.append(self.to_dict())

        Member.save_members(data)

        print("Member added successfully.")

    @staticmethod
    def delete_member(member_id):

        data = Member.load_members()

        new_data = [member for member in data if member["ID"] != member_id]

        Member.save_members(new_data)

        print("Member deleted successfully.")

    @staticmethod
    def update_member_info(member_id, **kwargs):

        data = Member.load_members()

        found = False

        for member in data:
            if member["ID"] == member_id:
                found = True

                for key, value in kwargs.items():
                    if key in member:
                        member[key] = value

                break

        if not found:
            print("Member not found.")
            return

        Member.save_members(data)

        print("Member updated successfully.")

    @staticmethod
    def get_member_by_id(member_id):
        members = Member.load_members()

        for member in members:
            if member["ID"] == member_id:
                return member

        return None


class LibraryRepository(ABC):
    @abstractmethod
    def borrow_book(self, member, book, to_date):
        pass


class LibraryService:
    record_storage = "record.json"

    @staticmethod
    def _load_records():
        try:
            with open(LibraryService.record_storage, "r") as file:
                content = file.read().strip()
                if not content:
                    return []
                return json.loads(content)
        except FileNotFoundError:
            return []

    @staticmethod
    def _save_records(records):
        with open(LibraryService.record_storage, "w") as file:
            json.dump(records, file, indent=4)

    @staticmethod
    def borrow_book(member, book, to_date):
        if not book.available:
            raise ValueError(f"Book '{book.title}' is already borrowed.")

        if len(member.borrowed_books) == member.max_allowed_books:
            raise ValueError("You have reached the maximum allowed books limit.")

        if member.fine_balance > 0:
            raise ValueError("You have a pending fine balance. Please pay it to borrow new books.")

        book.available = False
        book.update_book(book.id, Available=book.available)

        member.borrowed_books.append(book.id)
        Member.update_member_info(member.id, Borrowed_books=member.borrowed_books)
        
        records = LibraryService._load_records()
        records.append(
            {
                "Member ID": member.id,
                "Book ID": book.id,
                "From Date": datetime.now().strftime("%Y-%m-%d"),
                "To Date": to_date,
                "Returned": False,
            }
        )
        LibraryService._save_records(records)

        print(f"You borrowed {book.title} successfully.")

    @staticmethod
    def return_book(member, book):
        if book.id not in member.borrowed_books:
            raise ValueError("Record error: This member has not borrowed this book.")

        book.available = True
        book.update_book(book.id, Available=book.available)

        records = LibraryService._load_records()
        for record in records:
            if record["Book ID"] == book.id and record["Member ID"] == member.id:
                record["Returned"] = True
                break

        LibraryService._save_records(records)

        member.borrowed_books.remove(book.id)
        Member.update_member_info(member.id, Borrowed_books=member.borrowed_books)
        
        print(f"You returned {book.title} successfully.")

    @staticmethod
    def pay_fine(member, amount):
        if amount <= 0:
            print("Amount must be greater than 0.")
            return

        if member.fine_balance == 0:
            print("You don't have any fine balance.")
            return

        member.fine_balance -= amount
        if member.fine_balance < 0:
            member.fine_balance = 0

        records = LibraryService._load_records()
        for record in records:
            if record["Member ID"] == member.id:
                record["Fine_balance"] = member.fine_balance
                break

        LibraryService._save_records(records)

        print("Fine paid successfully.")

    @staticmethod
    def calculate_fine(member, book):
        records = LibraryService._load_records()

        for record in records:
            if (
                record["Book ID"] == book.id
                and record["Member ID"] == member.id
                and not record["Returned"]
            ):
                to_date = datetime.strptime(record["To Date"], "%Y-%m-%d")
                today = datetime.now()

                if today > to_date:
                    days_overdue = (today - to_date).days
                    fine_amount = (
                        days_overdue * 1
                    )  # Assuming fine is 1 unit pe    r day
                    member.fine_balance += fine_amount
                    LibraryService._save_records(records)

                    print(
                        f"You have a fine of {fine_amount} units for overdue book: {book.title}."
                    )
                else:
                    print("You don't have any fine balance for this book.")
                break

    @staticmethod
    def show_records():
        records = LibraryService._load_records()

        if not records:
            print("No records found.")
            return

        for record in records:
            print(f"Member ID: {record['Member ID']}")
            print(f"Book ID: {record['Book ID']}")
            print(f"From Date: {record['From Date']}")
            print(f"To Date: {record['To Date']}")
            print(f"Returned: {record['Returned']}")
            print("-" * 30)

    @staticmethod
    def show_returned_books():
        records = LibraryService._load_records()

        for record in records:
            if record["Returned"]:
                print(f"Member ID: {record['Member ID']}")
                print(f"Book ID: {record['Book ID']}")
                print(f"From Date: {record['From Date']}")
                print(f"To Date: {record['To Date']}")
                print(f"Returned: {record['Returned']}")
                print("-" * 30)

    @staticmethod
    def show_unreturned_books():
        records = LibraryService._load_records()

        for record in records:
            if not record["Returned"]:
                print(f"Member ID: {record['Member ID']}")
                print(f"Book ID: {record['Book ID']}")
                print(f"From Date: {record['From Date']}")
                print(f"To Date: {record['To Date']}")
                print(f"Returned: {record['Returned']}")
                print("-" * 30)


# -------------------------
# Module CLI helper functions
# -------------------------


def _print_book(book):
    print(f"ID : {book['ID']}")
    print(f"Title : {book['Title']}")
    print(f"Author : {book['Author']}")
    print(f"Category : {book['Category']}")
    print(f"Language : {book['Language']}")
    print(f"Pages : {book['Pages']}")
    print(f"Rating : {book['Rating']}")
    print(f"Available : {book['Available']}")
    print("-" * 30)


def _print_member(member):
    print(f"ID : {member['ID']}")
    print(f"Name : {member['Name']}")
    print(f"Email : {member['Email']}")
    print(f"Phone : {member['Phone']}")
    print(f"Created at : {member.get('Created_at', '')}")
    print(f"Borrowed books : {member.get('Borrowed_books', [])}")
    print(f"Max allowed books : {member.get('Max_allowed_books', 5)}")
    print(f"Fine balance : {member.get('Fine_balance', 0)}")
    print("-" * 30)


def _find_book(book_id):
    return next((book for book in Book.load_data() if book["ID"] == book_id), None)


def _find_member(member_id):
    return Member.get_member_by_id(member_id)


def _save_member_data(member_data):
    members = Member.load_members()
    for index, existing_member in enumerate(members):
        if existing_member["ID"] == member_data["ID"]:
            members[index] = member_data
            Member.save_members(members)
            return
    members.append(member_data)
    Member.save_members(members)


def add_book():
    try:
        title = input("Title: ").strip()
        author = input("Author: ").strip()
        category = input("Category: ").strip()
        language = input("Language: ").strip()
        pages = int(input("Pages: ").strip())
        rating = float(input("Rating (0-5): ").strip())

        book = Book.create(title, author, category, language, pages, rating)
        book.add_book()
    except Exception as ex:
        print(f"Error: {ex}")


def remove_book():
    try:
        book_id = int(input("Book ID: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    if not _find_book(book_id):
        print("Book not found.")
        return

    Book.delete_book(book_id)


def update_book():
    try:
        book_id = int(input("Book ID: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    book = _find_book(book_id)
    if not book:
        print("Book not found.")
        return

    updates = {}
    title = input("New title (leave blank to keep current): ").strip()
    if title:
        updates["Title"] = title
    author = input("New author (leave blank to keep current): ").strip()
    if author:
        updates["Author"] = author
    category = input("New category (leave blank to keep current): ").strip()
    if category:
        updates["Category"] = category
    language = input("New language (leave blank to keep current): ").strip()
    if language:
        updates["Language"] = language
    pages = input("New pages (leave blank to keep current): ").strip()
    if pages:
        try:
            updates["Pages"] = int(pages)
        except ValueError:
            print("Pages must be an integer.")
            return
    rating = input("New rating (0-5, leave blank to keep current): ").strip()
    if rating:
        try:
            updates["Rating"] = float(rating)
        except ValueError:
            print("Rating must be a number.")
            return

    if not updates:
        print("No changes provided.")
        return

    Book.update_book(book_id, **updates)


def show_books():
    Book.show_books()


def show_book_by_id():
    try:
        book_id = int(input("Book ID: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    Book.show_book_by_id(book_id)


def add_member():
    try:
        name = input("Name: ").strip()
        email = input("Email: ").strip()
        phone = input("Phone: ").strip()
        password = input("Password: ").strip()

        member = Member.create(name, email, phone, password)
        member.add_member()
    except Exception as ex:
        print(f"Error: {ex}")


def remove_member():
    try:
        member_id = int(input("Member ID: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    if not _find_member(member_id):
        print("Member not found.")
        return

    Member.delete_member(member_id)


def update_member():
    try:
        member_id = int(input("Member ID: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    member = _find_member(member_id)
    if not member:
        print("Member not found.")
        return

    updates = {}
    name = input("New name (leave blank to keep current): ").strip()
    if name:
        updates["Name"] = name
    email = input("New email (leave blank to keep current): ").strip()
    if email:
        updates["Email"] = email
    phone = input("New phone (leave blank to keep current): ").strip()
    if phone:
        updates["Phone"] = phone
    password = input("New password (leave blank to keep current): ").strip()
    if password:
        updates["Password"] = password

    if not updates:
        print("No changes provided.")
        return

    Member.update_member_info(member_id, **updates)


def show_members():
    members = Member.load_members()
    if not members:
        print("No members found.")
        return

    for member in members:
        _print_member(member)


def show_member_by_id():
    try:
        member_id = int(input("Member ID: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    member = _find_member(member_id)
    if not member:
        print("Member not found.")
        return

    _print_member(member)


def borrow_book():
    try:
        member_id = int(input("Member ID: ").strip())
        book_id = int(input("Book ID: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    default_date = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")
    to_date = (
        input(f"Return date (YYYY-MM-DD) [default {default_date}]: ").strip()
        or default_date
    )

    member_data = _find_member(member_id)
    book_data = _find_book(book_id)
    if not member_data:
        print("Member not found.")
        return
    if not book_data:
        print("Book not found.")
        return

    member_obj = Member.from_dict(member_data)
    book_obj = Book.from_dict(book_data)
    LibraryService.borrow_book(member_obj, book_obj, to_date)

    member_data["Borrowed_books"] = member_obj.borrowed_books
    _save_member_data(member_data)


def return_book():
    try:
        member_id = int(input("Member ID: ").strip())
        book_id = int(input("Book ID: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    member_data = _find_member(member_id)
    book_data = _find_book(book_id)
    if not member_data:
        print("Member not found.")
        return
    if not book_data:
        print("Book not found.")
        return

    member_obj = Member.from_dict(member_data)
    book_obj = Book.from_dict(book_data)
    LibraryService.return_book(member_obj, book_obj)

    member_data["Borrowed_books"] = member_obj.borrowed_books
    _save_member_data(member_data)


def show_records():
    LibraryService.show_records()


def show_returned_books():
    LibraryService.show_returned_books()


def show_unreturned_books_by_id():
    try:
        member_id = int(input("Member ID: ").strip())
    except ValueError:
        print("Invalid ID.")
        return

    member = _find_member(member_id)
    if not member:
        print("Member not found.")
        return

    records = LibraryService._load_records()
    printed = False
    for record in records:
        if record["Member ID"] == member_id and not record["Returned"]:
            print(f"Member ID: {record['Member ID']}")
            print(f"Book ID: {record['Book ID']}")
            print(f"From Date: {record['From Date']}")
            print(f"To Date: {record['To Date']}")
            print(f"Returned: {record['Returned']}")
            print("-" * 30)
            printed = True

    if not printed:
        print("No unreturned books found for this member.")


def pay_fine_balance():
    try:
        member_id = int(input("Member ID: ").strip())
        amount = float(input("Payment amount: ").strip())
    except ValueError:
        print("Invalid input.")
        return

    member_data = _find_member(member_id)
    if not member_data:
        print("Member not found.")
        return

    member_obj = Member.from_dict(member_data)
    LibraryService.pay_fine(member_obj, amount)

    member_data["Fine_balance"] = member_obj.fine_balance
    _save_member_data(member_data)

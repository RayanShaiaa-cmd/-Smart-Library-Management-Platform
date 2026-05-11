import models


def main():
    print("<<WELCOME IN OUR BOOKSHOP>>")
    print(
        "Book operation :\n"
        "    1-Add book.\n"
        "    2-Remove book.\n"
        "    3-Update book.\n"
        "    4-Show books.\n"
        "    5-Show book by id.\n"
    )
    print(
        "Member operation :\n"
        "    6-Add member.\n"
        "    7-Remove member.\n"
        "    8-Update member.\n"
        "    9-Show members.\n"
        "    10-Show member by id.\n"
    )
    print(
        "Library operation :\n"
        "    11-Borrow book.\n"
        "    12-Return book.\n"
        "    13-Show records.\n"
        "    14-Show returned book\n"
        "    15-Show unreturned book by id\n"
        "    16.Pay fine balance"
    )
    while True:
        try:
            choice = int(input("Enter your choice: "))
            if choice == 1:
                models.add_book()
            elif choice == 2:
                models.remove_book()
            elif choice == 3:
                models.update_book()
            elif choice == 4:
                models.show_books()
            elif choice == 5:
                models.show_book_by_id()
            elif choice == 6:
                models.add_member()
            elif choice == 7:
                models.remove_member()
            elif choice == 8:
                models.update_member()
            elif choice == 9:
                models.show_members()
            elif choice == 10:
                models.show_member_by_id()
            elif choice == 11:
                models.borrow_book()
            elif choice == 12:
                models.return_book()
            elif choice == 13:
                models.show_records()
            elif choice == 14:
                models.show_returned_books()
            elif choice == 15:
                models.show_unreturned_books_by_id()
            elif choice == 16:
                models.pay_fine_balance()
            else:
                print("Invalid choice. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a number.")


if __name__ == "__main__":
    main()

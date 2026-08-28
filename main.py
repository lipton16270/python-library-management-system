from library import Library


def pause():
    input("\nPress Enter to continue...")


def read_non_empty(prompt):
    value = input(prompt).strip()
    if not value:
        raise ValueError("Input cannot be empty.")
    return value


def add_book(library):
    print("\n----- Add New Book -----")
    title = read_non_empty("Enter Book Title : ")
    author = read_non_empty("Enter Author : ")
    isbn = read_non_empty("Enter ISBN : ")

    library.add_book(title, author, isbn)
    print("Book added successfully!")


def register_member(library):
    print("\n----- Register Member -----")
    member_id = read_non_empty("Enter Member ID : ")
    name = read_non_empty("Enter Name : ")

    age_text = read_non_empty("Enter Age : ")
    try:
        age = int(age_text)
    except ValueError:
        raise ValueError("Age must be a valid number.")

    library.register_member(member_id, name, age)
    print("Member registered successfully!")


def borrow_book(library):
    print("\n------ Borrow Book ------")
    member_id = read_non_empty("Enter Member ID : ")
    isbn = read_non_empty("Enter Book ISBN : ")
    print(library.borrow_book(member_id, isbn))


def return_book(library):
    print("\n------ Return Book ------")
    member_id = read_non_empty("Enter Member ID : ")
    isbn = read_non_empty("Enter Book ISBN : ")
    print(library.return_book(member_id, isbn))


def search_book(library):
    print("\n------ Search Book ------")
    title = read_non_empty("Enter Book Title : ")
    library.search_book(title)


def show_menu():
    print("\n=========================================")
    print("       LIBRARY MANAGEMENT SYSTEM")
    print("=========================================")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Show All Books")
    print("6. Show All Members")
    print("7. Search Book")
    print("8. Exit")


def main():
    library = Library()

    while True:
        show_menu()

        try:
            choice = input("Enter your choice: ").strip()

            if choice == "1":
                add_book(library)
            elif choice == "2":
                register_member(library)
            elif choice == "3":
                borrow_book(library)
            elif choice == "4":
                return_book(library)
            elif choice == "5":
                library.show_books()
            elif choice == "6":
                library.show_members()
            elif choice == "7":
                search_book(library)
            elif choice == "8":
                print("Thank you for using Library Management System.")
                print("Goodbye!")
                break
            else:
                raise ValueError("Invalid menu choice.")

        except ValueError as error:
            print(f"Error: {error}")
        except Exception as error:
            print(f"Unexpected error: {error}")

        if choice != "8":
            pause()


if __name__ == "__main__":
    main()

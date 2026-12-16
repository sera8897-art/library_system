from library_system import * 
 
if __name__ == "__main__":

    print("=== Starting Library Management System ===\n")

    # Create a library instance
    my_library = Library("City University Library")
    print(f"Library Name: {my_library.name}")

    # Update the library name using the setter
    my_library.name = "Central Academic Library"
    print(f"Updated Library Name: {my_library.name}\n")

    print(f"\nTotal books in the library: {Book.get_total_books()}")
    print(Library.library_rules())

    # Create book instances
    book1 = Book("The Great Gatsby", "F. Scott Fitzgerald")
    book2 = Book("Python Crash Course", "Eric Matthes")
    book3 = ScienceBook("A Brief History of Time", "Stephen Hawking", "Physics")

# # 1. LibraryItem: title (getter & setter)
    # print("Title:", book1.title)
    # book1.title = "Gatsby Updated"
    # print("Updated Title:", book1.title)

# # 2. Book: author (getter & setter), is_borrowed, status
    # print("Author:", book1.author)
    # book1.author = "Fitzgerald"
    # print("Updated Author:", book1.author)
    # print("Is Borrowed:", book1.is_borrowed)
    # print("Status:", book1.status)

# # 3. ScienceBook: subject (getter & setter)
    # print("Subject:", book3.subject)
    # book3.subject = "Astrophysics"
    # print("Updated Subject:", book3.subject)

    
    #  Add books to the library collection
    my_library.add_book(book1)
    my_library.add_book(book2)
    my_library.add_book(book3)

    while True:
        Library.menu_list()
        print("6. Borrow Book")
        print("7. Return Book")
        choice = input("Choose a number : ").strip()

        if choice == "1":
            title = input("Title: ").strip()
            author = input("Author: ").strip()
            kind = input("Science book? (y/n): ").strip().lower()
            if kind == "y":
                subject = input("Subject: ").strip()
                my_library.add_book(ScienceBook(title, author, subject))
            else:
                my_library.add_book(Book(title, author))
                
        elif choice == "2":
            title = input("Title to remove: ").strip()
            book = my_library.find_book(title)
            if book:
                my_library.remove_book(book)
            else:
                print("Not found.")

        elif choice == "3":
            title = input("Title to find: ").strip()
            book = my_library.find_book(title)
            print(book.get_details() if book else "Not found.")

        elif choice == "4":
            my_library.show_catalog()

        elif choice == "6":
            title = input("Title to borrow: ").strip()
            book = my_library.find_book(title)
            if book:
                book.borrow_book()
            else:
                print("Not found.")

        elif choice == "7":
            title = input("Title to return: ").strip()
            book = my_library.find_book(title)
            if book:
                book.return_book()
            else:
                print("Not found.")

        elif choice == "5":
            print("Bye!")
            break
        
        else:
            print("Invalid choice.")


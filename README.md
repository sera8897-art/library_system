Library Management System (Python OOP) :

A modular Object-Oriented Programming (OOP) library management system built with Python.
It models books, specialized scientific books, and library catalog operations with encapsulated attributes and data validation.

===== Features & OOP Concepts =====
1) Encapsulation & Properties: Protected attributes (_title, _author, _name, _books_list) managed via @property and @setter with input validation.
2) Single Inheritance: ScienceBook inherits from the base Book class using super().__init__() and adds a subject attribute.
3) Class Attributes & Methods: Tracks total created book instances via Book.total_books and Book.get_total_books().
4) Library Operations: Add, remove, search, borrow, and return books through the Library class.
5) Abstraction & polymorphism: Library (ABC) defines the base interface and get_details(), while ScienceBook ovverrides get_details() and __str__, and print_item_info() demonstrates.
   
===== Project Structure =====
library_system.py: Core classes (Book, ScienticBook, and Library).
main.py: Entry point demonstrating object creation, inheritance, property access/updates and CLI library operations.

===== Team Members & Branches =====
1) Tayba (Tayba branch)
2) Mohammed (mohammed branch)
   
===== How to Run =====
python main.py

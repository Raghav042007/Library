from list import *

def issue_books():
    name=input("Enter the book name:")
    if name in books:
        books.remove(name)
        issued_books.append(name)
        print("Books issued")
    else:
        print("Book not available")
from list import *
def return_books():
    name=input("Enter the name of book:")
    if name in issued_books:
        issued_books.remove(name)
        books.append(name)
        print("Book return")
    else:
        print("Book not issued")
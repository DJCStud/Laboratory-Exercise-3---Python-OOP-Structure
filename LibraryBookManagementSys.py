class Book:
    def __init__(self, Title, Auth, YearPub):
        self.Title = Title
        self.Auth = Auth
        self.YearPub = YearPub
        self.available = True

    def borrow_book(self):
        if self.available:
            self.available = False
            print("\nBook successfuly burrowed.\n")
        else:
            print("\nBook is already burrowed.\n")

    def return_book(self):
        if not self.available:
            self.available = True
            print("\nBook succesfully returned.\n")
        else:
            print("\nBook was not burrowed.\n")

    def is_available(self):
        if self.available:
            return "Available"
        else:
            return "Not Available"

    def display_info(self):
        print("\n-Book Information-")
        print("Title: ", self.Title)
        print("Author: ", self.Auth)
        print("Publication Year: ", self.YearPub)
        print("Status: ", self.is_available(),"\n")

def add_book():
    Title = input("Enter Book Title: ")
    Auth = input("Enter Author Name: ")
    YearPub = input("Enter Publication Year: ")
    return Title, Auth, YearPub

print("-Library Book Management System Menu-")

print("Book 1")
Title, Auth, YearPub = add_book()
book1 = Book(Title, Auth, YearPub)

print("Book 2")
Title, Auth, YearPub = add_book()
book2 = Book(Title, Auth, YearPub)

print("Book 3")
Title, Auth, YearPub = add_book()
book3 = Book(Title, Auth, YearPub)

while(True):

    print("1. Burrow a book\n2. Return a book\n3. Display book information\n4. Exit")
    Choice = input("Input Choice(1-6): ")
    
    #Burrow Book
    if Choice == "1":
        BookChoice = input("Choose Book(1-3): ")
        if BookChoice == "1":
            book1.borrow_book()
        elif BookChoice == "2":
            book2.borrow_book()
        elif BookChoice == "3":
            book3.borrow_book()
        else:
            print("Invalid Book(1-3)")

    #Return Book
    elif Choice == "2":
        BookChoice = input("Choose Book(1-3): ")
        if BookChoice == "1":
            book1.return_book()
        elif BookChoice == "2":
            book2.return_book()
        elif BookChoice == "3":
            book3.return_book()
        else:
            print("Invalid Book(1-3)")

    #Display book Info
    elif Choice == "3":
        BookChoice = input("Choose Book(1-3): ")
        if BookChoice == "1":
            book1.display_info()
        elif BookChoice == "2":
            book2.display_info()
        elif BookChoice == "3":
            book3.display_info()
        else:
            print("Invalid Book(1-3)")

    #Exit System
    elif Choice == "4":
        print("Program Ended")
        break

    else:
        print("\nInvalid Choice Input(1-4):\n")
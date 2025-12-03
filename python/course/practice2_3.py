class Room:
    def __init__(self):
        self.books = []
        self.members = []
    
class LibraryMembers(Room):
    def __init__(self):
        Room.__init__(self)
    def load_members(self):
        with open("library_members.txt",'r') as lm:
            self.members = [line.split(",") for line in lm.readlines()]
        
    def add_members(self):
        self.member = []
        id = input("Enter College Id:  ")
        if id == "back":
            return
        name = input("Enter Student Name:  ")
        if name == "back":
            return
        email = input("Enter Email Id:  ")
        if email == "back":
            return
        mobile = input("Enter Mobile No.:  ")
        if mobile == "back":
            return
        self.member.append(id)
        self.member.append(name)
        self.member.append(email)
        self.member.append(mobile)
        self.member.append("\n")
        self.members.append(self.member)
        print(f"A new Member with name '{name}' is added.")
    def save_members(self):
        with open("library_members.txt",'w') as lm:
            for x in self.members:
                for y in  x:
                    if y == "\n":
                        lm.write(y)
                    else:
                        lm.write(f"{y},")
    def show_members(self):
        print(f"{'Id':<5}{'Name':<10}{'Email':<20}{'Mobile. No.'}")
        print(f"{'-'*50}")
        for x in self.members:
            print(f"{x[0]:<5}{x[1]:<10}{x[2]:<20}{x[3]}")

    def remove_members(self):
        name = input("Enter the Name or Id of member that want to quit the library:  ")
        if name == "back":
            return
        for x in self.members:
            if name in x:
                self.members.remove(x)
                print(f"A member with name or Id '{name}' is removed.")
                break
        else:
            print("No Member found with this Name")

class LibraryBooks(LibraryMembers):
    def __init__(self):
        LibraryMembers.__init__(self)
    def load_books(self):
        with open("library_books.txt",'r') as lb:
            self.books = [line.split(",") for line in lb.readlines()]

    def add_book(self):
        self.book = []
        ref = input("Enter book reference No.:  ")
        if ref == "back":
            return
        book = input("Enter Name of book to Add in Library:  ")
        if book == "back":
            return
        author = input("Enter book's author or publication's name:  ")
        if author == "back":
            return
        self.book.append(ref)
        self.book.append(book)
        self.book.append(author)
        self.book.append("\n")
        self.books.append(self.book)
        print(f"A new book with name '{book}' is added.")
    def save_book(self):
        with open("library_books.txt",'w') as lb:
            for x in self.books:
                for y in x:
                    if y == "\n":
                        lb.write(y)
                    else:
                        lb.write(f"{y},")

    def show_books(self):
        print(f"{'Ref.no.':<10}{'Book Name':<15}{'Author'}")
        print(f"{'-'*30}")
        for x in self.books:
            print(f"{x[0]:<10}{x[1]:<15}{x[2]}")    
        
    def remove_book(self):
        book = input("Ente the Name or ref. no. of Book to remove it from the library:  ")
        if book == "back":
            return
        for x in self.books:
            if book in x:
                self.books.remove(x)
                print(f"A book with name or ref. no. '{book}' is removed.")
                break
        else:
            print("No Book found with this Name.")

class Library(LibraryBooks):
    def __init__(self):
        LibraryBooks.__init__(self)
        pass
    def run(self):
        print("This is a simple library program in which you can add,remove and show the members or books from the library.")
        print("Choose one option from below to operate--")
        while True:
            print(f"{'-'*10}1. for Member Section.")
            print(f"{'-'*10}2. for Book Store.")
            print(f"{'-'*10}3. for Exit.")
            A = input("Choose one from above to go further:")
            if A == '1':
                self.load_members()
                print("Welcome to Member Section:")
                print(f"{'-'*20}1.For See the list of Members of library.")
                print(f"{'-'*20}2.For ADD a new Member to library.")
                print(f"{'-'*20}3.For Delete a Member Account from library.")
                print(f"{'-'*20}4.For Exit from library.")
                while True:
                    B = input("Enter Your Choice:")
                    if B == '1':
                        self.show_members()
                    elif B == '2':
                        self.add_members()
                        self.save_members()
                    elif B == '3':
                        self.remove_members()
                        self.save_members()
                    elif B == '4':
                        break
                    else:
                        print("Wrong Input")
            elif A == '2':
                self.load_books()
                print("Welcome to Book Gallary:")
                print(f"{'-'*20}1.For See the list of books avialable in  library.")
                print(f"{'-'*20}2.For ADD a new Book to library.")
                print(f"{'-'*20}3.For Remove a book from library.")
                print(f"{'-'*20}4.For Exit from library.")
                while True:
                    B = input("Enter Your Choice:")
                    if B == '1':
                        self.show_books()
                    elif B == '2':
                        self.add_book()
                        self.save_book()
                    elif B == '3':
                        self.remove_book()
                        self.save_book()
                    elif B == '4':
                        break
                    else:
                        print("Wrong Input")
            elif A == '3':
                break
            else:
                print("Wrong Input")

s1 = Library()
s1.run()

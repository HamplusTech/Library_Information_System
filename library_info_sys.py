import json
import os

class Book:
    def __init__ (self, id: int, author: str, title: str, isbn: int, genre: str, publisher: str, year: int):
        self.id = id
        self.author = author
        self.title = title
        self.isbn = isbn
        self.genre = genre
        self.publisher = publisher
        self.year = year

    # converts the initialized class/object to a dictionary
    def to_dict(self):
        return {
            "id": self.id,
            "author": self.author,
            "title": self.title,
            "isbn": self.isbn,
            "genre": self.genre,
            "publisher": self.publisher,
            "year": self.year
        }
    def to_dict_2(self):
        return { 
            self.id : 
            {
                "id": self.id,
                "author": self.author,
                "title": self.title,
                "isbn": self.isbn,
                "genre": self.genre,
                "publisher": self.publisher,
                "year": self.year
            }
        }
    
class ManageBooks:
    def __init__(self, path="library.json"):
        self.path = path
        self.books = self.load_books()

    def load_books(self):
        try:
            with open(self.path, 'r') as file:
                return json.load(file)
        except json.JSONDecodeError:
            return []

    def is_available (self, id):
        self.id = id
        contents = self.load_books()
        ids = [content['id'] for content in contents]
        titles = [content['title'] for content in contents]
        if id in ids:
            return f"The Book - '{titles[ids.index(id)]}' is available"
        else:
            try:
                title = titles[ids.index(id)]
            except ValueError:
                return f"The Book id - '{self.id}' is not available"

    def add (self, book):
        contents = self.load_books()
        ids = [content['id'] for content in contents]
        if book.id in ids:
            print("Book already exist")
        else:
            self.books.append(book.to_dict())
            print(f"The book - '{book.title}' has been added to the shelf successfully.")


    def save(self):
        with open(self.path, "w") as file:
            json.dump (self.books, file, indent = 4)
            return f"Books save to - {self.path} successfully."

class User:
    def __init__(self, user_id:int, name:str, phone:int, email:str):
        self.user_id = user_id
        self.name = name
        self.phone = phone
        self.email = email
        self.borrowed_books = []

    def to_dict(self):
        return { 
            self.phone : 
            {
                "user_id": self.user_id,
                "name": self.name,
                "phone": self.phone,
                "email": self.email,
            }
        }

class ManageUser:
    def __init__(self, path="users.json"):
        self.path = path
        self.users = self.load_users()

    def load_users(self):
        if os.path.exists(self.path) and os.path.getsize(self.path) > 0:
            try:
                with open(self.path, 'r') as file:
                    return json.load(file)
            except json.JSONDecodeError:
                return {}
        return {}
    
    def add (self, users):
        contents = self.load_users()
        phone = [int(key) for key in contents.keys()]
        # print(users.phone)
        if users.phone in phone:
            print("User already exist")
        else:
            self.users.update(users.to_dict())
            print(f"The User - '{users.name}' has been registered successfully.")

    def save(self):
        with open(self.path, "w") as file:
            json.dump (self.users, file, indent = 4)
            return f"Users successfully saved to - {self.path}."

    def borrow_book(self, book):
        if book.available:
            book.available = False
            self.borrowed_books.append(book)
            print(f"{self.name} has borrowed '{book.title}'.")
        else:
            print(f"Sorry, '{book.title}' is currently not available.")

    def return_book(self, book):
        if book in self.borrowed_books:
            book.available = True
            self.borrowed_books.remove(book)
            print(f"{self.name} has returned '{book.title}'.")
        else:
            print(f"{self.name} does not have '{book.title}'.")

    def __str__(self):
        return f"User: {self.name} (ID: {self.user_id})"
        
#usage
lib = ManageBooks() #Initialization of the system

#Objects creation
book1 = Book(1, "Eke Uchenna", "Principles of Programming", 2232, "Non Fiction", "Eke Uchenna Publishers", 2012)
book2 = Book(2, "Irene Ezechi", "Intro to Python", 34534, "Non Fiction", "IE Prints", 2003)
book3 = Book(3, "Irene Ezechi", "Intro to Python in Simple way", 34534, "Non Fiction", "IE Prints", 2003)

#adding created objects
lib.add(book1)
lib.add(book2)
lib.add(book3)
print(lib.is_available(4))

usr = ManageUser()

user1 = User(1, "Paul", 7063027027, "hampo@gmail.com")

usr.add(user1)


#saving created objects
print(lib.save())
print(usr.save())


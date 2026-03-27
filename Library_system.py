class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = True
        
    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"'{self.title}' by {self.author} (ISBN: {self.isbn}) — status"
    
    def display(self):
        print(f"    Title  : {self.title}")
        print(f"    Author : {self.author}")
        print(f"    ISBN   : {self.isbn}")
        print(f"    Status : {self.get_status()}")
        
class Library:
    def __init__(self, books, members):
        self.books = []
        self.members = []
        
    def _find_book_by_isbn(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                return book
        return None
 
        
    def add_book(self, title, author, isbn):
            if self.find_book_by_isbn:
                self.books.remove(book)
                print(f"Book '{book.title}' removed successfully.")
                return print("Book not found.")
        
    def add_member(self, member_name):
        if member_name in self.members:
            print(f"Member '{member_name}' is already registered")
            return
        self.members.append(member_name)
        print(f"Member '{member_name}' added successfully.")
        
    def remove_member(self, member_name):
        if member_name in self.members:
            self.members.remove(member_name)
            print(f"Member '{member_name}' has been successfully removed")
        else:
            print("member not found")
            
    def borrow_book(self, isbn, member_name):
        target_book = None
        for book in self.books:
            if book.isbn == isbn:
                target_book = book
                break
        if target_book is None:
            print("Book not found.")
            return
 
        if not target_book.available:
            print("Book is currently borrowed.")
            return
 
        if member_name not in self.members:
            print("Member not found.")
            return
        target_book.available = False
        print(f"'{target_book.title}' successfully borrowed by {member_name}.")
        
    def return_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                if book.available:
                    print(f"'{book.title}' was not borrowed.")
                    return
                book.available = True
                print(f"'{book.title}' returned successfully.")
                return
        print("Book not found.")
    def display_book(self):
        if not self.books:
            print("No books in the library")
            return
            print("\n<<< Book in Library >>> ")
            for book in self.book:
                print(f" {book}")
    
    def display_members(self):
        if not self.member:
            print("No registered member")
            return
        print("\n<<< Registered members >>> ")
        for members in self.members:
            print(f" {members}")
            
            
    
            
                
                
            
 
             
            
    
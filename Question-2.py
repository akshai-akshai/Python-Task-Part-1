class Book:
    title = ''
    author = ''
    available = True 

    def show_info(self):
        status = 'Available' if self.available else 'Borrowed'
        print('Title:', self.title, '-', 'Author', self.author, '-', 'Availability', status)


class Member:
    name = ''
    borrowed_books = [] 


class Library:
    books = []

    def add_book(self, book):
        self.books.append(book)

    def show_books(self):
        print('Books in Library:')
        for book in self.books:
            book.show_info()

    def borrow_book(self, member, book_title):
        for book in self.books:
            if book.title == book_title:
                if book.available:
                    book.available = False
                    member.borrowed_books.append(book_title)
                    print(member.name, "borrowed", book_title)
                    return
                else:
                    print("Error: Book is currently unavailable.")
                    return
        print("Error: Book not found.")

    def return_book(self, member, book_title):
        for book in self.books:
            if book.title == book_title and book_title in member.borrowed_books:
                book.available = True
                member.borrowed_books.remove(book_title)
                print(member.name, "returned", book_title)
                return
        print("Error: Book not found or not borrowed.")


lib = Library()

b1 = Book()
b1.title = "The Signature"
b1.author = "John Luther"
b2 = Book()
b2.title = "The Play Maker"
b2.author = "Steven Gerrad"

lib.add_book(b1)
lib.add_book(b2)

m1 = Member()
m1.name = "Alonsa"
m1.borrowed_books = []

lib.show_books()
lib.borrow_book(m1, "The Signature")  
lib.borrow_book(m1, "Python Basics")    
lib.return_book(m1, "Python Basics")    
lib.show_books()






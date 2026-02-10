import json
import os

class Book:
    def __init__(self, title, author):
        self.__title = title
        self.__author = author
        self.__status = "доступна"
    
    def get_title(self):
        return self.__title
    
    def get_author(self):
        return self.__author
    
    def get_status(self):
        return self.__status
    
    def set_status(self, status):
        self.__status = status
    
    def to_dict(self):
        return {
            "title": self.__title,
            "author": self.__author,
            "status": self.__status
        }
    
    @staticmethod
    def from_dict(data):
        book = Book(data["title"], data["author"])
        book.set_status(data["status"])
        return book

class User:
    def __init__(self, name):
        self.__name = name
        self.__borrowed_books = []
    
    def get_name(self):
        return self.__name
    
    def get_borrowed_books(self):
        return self.__borrowed_books
    
    def borrow_book(self, book_title):
        self.__borrowed_books.append(book_title)
    
    def return_book(self, book_title):
        if book_title in self.__borrowed_books:
            self.__borrowed_books.remove(book_title)
            return True
        return False
    
    def to_dict(self):
        return {
            "name": self.__name,
            "borrowed_books": self.__borrowed_books
        }
    
    @staticmethod
    def from_dict(data):
        user = User(data["name"])
        for book in data["borrowed_books"]:
            user.borrow_book(book)
        return user

class Library:
    def __init__(self):
        self.__books = []
        self.__users = []
        self.__librarians = ["Анна", "Иван", "Мария"]
    
    def add_book(self, book):
        self.__books.append(book)
    
    def remove_book(self, book_title):
        for book in self.__books:
            if book.get_title() == book_title:
                self.__books.remove(book)
                return True
        return False
    
    def add_user(self, user):
        self.__users.append(user)
    
    def get_books(self):
        return self.__books
    
    def get_users(self):
        return self.__users
    
    def find_book(self, title):
        for book in self.__books:
            if book.get_title() == title:
                return book
        return None
    
    def find_user(self, name):
        for user in self.__users:
            if user.get_name() == name:
                return user
        return None
    
    def check_librarian(self, name):
        return name in self.__librarians
    
    def save_data(self):
        data = {
            "books": [book.to_dict() for book in self.__books],
            "users": [user.to_dict() for user in self.__users]
        }
        with open("library_data.txt", "w") as f:
            json.dump(data, f)
    
    def load_data(self):
        if os.path.exists("library_data.txt"):
            with open("library_data.txt", "r") as f:
                data = json.load(f)
                self.__books = [Book.from_dict(b) for b in data["books"]]
                self.__users = [User.from_dict(u) for u in data["users"]]

class LibraryApp:
    def __init__(self):
        self.library = Library()
        self.current_user = None
        self.current_librarian = None
        self.library.load_data()
    
    def run(self):
        while True:
            print("\n Библиотечная система ")
            print("1. Войти как библиотекарь")
            print("2. Войти как пользователь")
            print("3. Выход")
            choice = input("Выберите роль: ")
            
            if choice == "1":
                self.librarian_login()
            elif choice == "2":
                self.user_login()
            elif choice == "3":
                self.library.save_data()
                break
    
    def librarian_login(self):
        name = input("Введите имя: ")
        if self.library.check_librarian(name):
            self.current_librarian = name
            print(f"Добро пожаловать, {name}!")
            self.librarian_menu()
        else:
            print("Вы не библиотекарь")
    
    def user_login(self):
        name = input("Введите имя: ")
        self.current_user = self.library.find_user(name)
        if self.current_user:
            print(f"Добро пожаловать, {name}!")
            self.user_menu()
        else:
            print("Пользователь не найден. Обратитесь к библиотекарю.")
    
    def librarian_menu(self):
        while True:
            print(f"\n Меню библиотекаря ({self.current_librarian}) ")
            print("1. Добавить книгу")
            print("2. Удалить книгу")
            print("3. Зарегистрировать пользователя")
            print("4. Просмотреть всех пользователей")
            print("5. Просмотреть все книги")
            print("6. Выйти")
            choice = input("Выберите действие: ")
            
            if choice == "1":
                title = input("Название книги: ")
                author = input("Автор: ")
                self.library.add_book(Book(title, author))
                print("Книга добавлена")
            elif choice == "2":
                title = input("Название книги для удаления: ")
                if self.library.remove_book(title):
                    print("Книга удалена")
                else:
                    print("Книга не найдена")
            elif choice == "3":
                name = input("Имя нового пользователя: ")
                self.library.add_user(User(name))
                print("Пользователь зарегистрирован")
            elif choice == "4":
                users = self.library.get_users()
                if users:
                    for user in users:
                        books = user.get_borrowed_books()
                        print(f"- {user.get_name()}: {len(books)} книг")
                        if books:
                            for book in books:
                                print(f"  * {book}")
                else:
                    print("Пользователей нет")
            elif choice == "5":
                books = self.library.get_books()
                if books:
                    for book in books:
                        print(f"- {book.get_title()} ({book.get_author()}) - {book.get_status()}")
                else:
                    print("Книг нет")
            elif choice == "6":
                break
    
    def user_menu(self):
        while True:
            print(f"\nМеню пользователя ({self.current_user.get_name()}) ")
            print("1. Просмотреть доступные книги")
            print("2. Взять книгу")
            print("3. Вернуть книгу")
            print("4. Мои книги")
            print("5. Выйти")
            choice = input("Выберите действие: ")
            
            if choice == "1":
                books = self.library.get_books()
                available = [b for b in books if b.get_status() == "доступна"]
                if available:
                    for book in available:
                        print(f"- {book.get_title()} ({book.get_author()})")
                else:
                    print("Нет доступных книг")
            elif choice == "2":
                title = input("Название книги: ")
                book = self.library.find_book(title)
                if book:
                    if book.get_status() == "доступна":
                        book.set_status("выдана")
                        self.current_user.borrow_book(title)
                        print("Книга выдана")
                    else:
                        print("Книга уже выдана")
                else:
                    print("Книга не найдена")
            elif choice == "3":
                title = input("Название книги: ")
                book = self.library.find_book(title)
                if book:
                    if self.current_user.return_book(title):
                        book.set_status("доступна")
                        print("Книга возвращена")
                    else:
                        print("Эта книга не была вами взята")
                else:
                    print("Книга не найдена")
            elif choice == "4":
                books = self.current_user.get_borrowed_books()
                if books:
                    print("Ваши книги:")
                    for book in books:
                        print(f"- {book}")
                else:
                    print("У вас нет книг")
            elif choice == "5":
                break

if __name__ == "__main__":
    app = LibraryApp()
    app.run()
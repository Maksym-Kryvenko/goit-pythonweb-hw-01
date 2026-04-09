from abc import ABC, abstractmethod
from typing import Optional
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("SolidPrinciples")

class Book:
    def __init__(self, title: str, author: str, year: str) -> None:
        self.title = title
        self.author = author
        self.year = year


class LibraryInterface(ABC):
    @abstractmethod
    def add_book(self, title: str, author: str, year: str) -> None:
        pass

    @abstractmethod
    def remove_book(self, title: str) -> None:
        pass

    @abstractmethod
    def show_books(self) -> None:
        pass


class BookStorage(ABC):
    @abstractmethod
    def append(self, book: Book) -> None:
        pass

    @abstractmethod
    def remove(self, title: str) -> None:
        pass

    @abstractmethod
    def find_by_title(self, title: str) -> Optional[Book]:
        pass

    @abstractmethod
    def show_books(self) -> None:
        pass


class SimpleBookStorage(BookStorage):

    def __init__(self) -> None:
        self.books = []

    def append(self, book: Book) -> None:
        self.books.append(book)

    def remove(self, title: str) -> None:
        book_to_remove = self.find_by_title(title)
        if book_to_remove:
            self.books.remove(book_to_remove)
            logger.info(f'Book "{book_to_remove.title}" removed successfully.')
        else:
            logger.warning(f'Book "{title}" not found in the library.')

    def find_by_title(self, title: str) -> Optional[Book]:
        for book in self.books:
            if book.title == title:
                return book
        return None

    def show_books(self) -> None:
        if not self.books:
            logger.info("No books available.")
        else:
            for book in self.books:
                logger.info(f'Title: {book.title}, Author: {book.author}, Year: {book.year}')


class Library(LibraryInterface):
    def __init__(self, storage: BookStorage) -> None:
        self.books = storage

    def add_book(self, title: str, author: str, year: str) -> None:
        self.books.append(Book(title, author, year))

    def remove_book(self, title: str) -> None:
        self.books.remove(title)

    def show_books(self) -> None:
        self.books.show_books()
        

class LibraryManager:
    def __init__(self, library: LibraryInterface) -> None:
        self.library = library

    def add_book(self, title: str, author: str, year: str) -> None:
        self.library.add_book(title, author, year)

    def remove_book(self, title: str) -> None:
        self.library.remove_book(title)

    def show_books(self) -> None:
        self.library.show_books()

def main():
    book_storage = SimpleBookStorage()
    library = Library(book_storage)
    manager = LibraryManager(library)
    
    while True:
        command = input("Enter command (add, remove, show, exit): ").strip().lower()
        
        if command == "add":
            title = input("Enter book title: ").strip()
            author = input("Enter book author: ").strip()
            year = input("Enter book year: ").strip()
            manager.add_book(title, author, year)
        elif command == "remove":
            title = input("Enter book title to remove: ").strip()
            manager.remove_book(title)
        elif command == "show":
            manager.show_books()
        elif command == "exit":
            break
        else:
            logger.warning("Invalid command. Please try again.")

if __name__ == "__main__":
    main()

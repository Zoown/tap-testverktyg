from .book import Book
from .favorite_books import FavoriteBooks


class BookStore:
    def __init__(self, favorite_books=None):
        self._books = []
        self._next_id = 1
        self.favorite_books = favorite_books if favorite_books is not None else FavoriteBooks()

    @property
    def books(self):
        return list(self._books)

    def addBook(self, author, title):
        if not author or not author.strip():
            raise ValueError("author is required")
        if not title or not title.strip():
            raise ValueError("title is required")

        book = Book(
            id=self._next_id,
            author=author.strip(),
            title=title.strip(),
        )
        self._next_id += 1
        self._books.append(book)
        return book

    def toggleFavorite(self, book_id):
        book = self._find_by_id(book_id)

        if book.is_favorite:
            book.is_favorite = False
            self.favorite_books.remove(book)
        else:
            book.is_favorite = True
            self.favorite_books.add(book)

        return book

    def _find_by_id(self, book_id):
        for book in self._books:
            if book.id == book_id:
                return book
        raise KeyError(f"No book with id {book_id}")
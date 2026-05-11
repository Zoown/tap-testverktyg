import pytest

from src.reading_list import Book, FavoriteBooks


@pytest.fixture
def book():
    return Book(id=1, author="Kent Beck", title="Test Driven Development")


@pytest.fixture
def favorite_books():
    return FavoriteBooks()


@pytest.mark.unit
def test_add_stores_book(favorite_books, book):
    favorite_books.add(book)

    assert favorite_books.books == [book]


@pytest.mark.unit
def test_add_same_book_only_once(favorite_books, book):
    favorite_books.add(book)
    favorite_books.add(book)

    assert favorite_books.books == [book]


@pytest.mark.unit
def test_remove_removes_book(favorite_books, book):
    favorite_books.add(book)

    favorite_books.remove(book)

    assert favorite_books.books == []


@pytest.mark.unit
def test_remove_missing_book_does_not_crash(favorite_books, book):
    favorite_books.remove(book)

    assert favorite_books.books == []
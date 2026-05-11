import pytest

from src.reading_list import BookStore, FavoriteBooks


@pytest.mark.integration
def test_book_store_adds_book_to_real_favorite_list():
    favorite_books = FavoriteBooks()
    store = BookStore(favorite_books=favorite_books)
    book = store.addBook("Kent Beck", "Test Driven Development")

    store.toggleFavorite(book.id)

    assert book.is_favorite is True
    assert favorite_books.books == [book]


@pytest.mark.integration
def test_book_store_removes_book_from_real_favorite_list():
    favorite_books = FavoriteBooks()
    store = BookStore(favorite_books=favorite_books)
    book = store.addBook("Kent Beck", "Test Driven Development")

    store.toggleFavorite(book.id)
    store.toggleFavorite(book.id)

    assert book.is_favorite is False
    assert favorite_books.books == []


@pytest.mark.integration
def test_book_store_keeps_favorites_separate_between_books():
    favorite_books = FavoriteBooks()
    store = BookStore(favorite_books=favorite_books)
    first_book = store.addBook("Kent Beck", "Test Driven Development")
    second_book = store.addBook("Martin Fowler", "Refactoring")

    store.toggleFavorite(second_book.id)

    assert first_book.is_favorite is False
    assert second_book.is_favorite is True
    assert favorite_books.books == [second_book]
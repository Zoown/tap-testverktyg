import pytest

from src.reading_list import BookStore, FavoriteBooks


@pytest.fixture
def favorite_books(mocker):
    return mocker.Mock(spec=FavoriteBooks)


@pytest.fixture
def store(favorite_books):
    return BookStore(favorite_books=favorite_books)


@pytest.mark.unit
def test_addBook_adds_book_to_store(store):
    book = store.addBook("Kent Beck", "Test Driven Development")

    assert book.id == 1
    assert book.author == "Kent Beck"
    assert book.title == "Test Driven Development"
    assert store.books == [book]


@pytest.mark.unit
def test_addBook_creates_unique_ids(store):
    first_book = store.addBook("Kent Beck", "Test Driven Development")
    second_book = store.addBook("Martin Fowler", "Refactoring")

    assert first_book.id != second_book.id
    assert second_book.id == 2


@pytest.mark.unit
def test_addBook_requires_author(store):
    with pytest.raises(ValueError):
        store.addBook("", "Clean Code")


@pytest.mark.unit
def test_addBook_requires_title(store):
    with pytest.raises(ValueError):
        store.addBook("Robert C. Martin", "")


@pytest.mark.unit
def test_toggleFavorite_adds_book_to_favorites(store, favorite_books):
    book = store.addBook("Kent Beck", "Test Driven Development")

    changed_book = store.toggleFavorite(book.id)

    assert changed_book.is_favorite is True
    favorite_books.add.assert_called_once_with(book)
    favorite_books.remove.assert_not_called()


@pytest.mark.unit
def test_toggleFavorite_removes_book_from_favorites(store, favorite_books):
    book = store.addBook("Kent Beck", "Test Driven Development")
    book.is_favorite = True

    changed_book = store.toggleFavorite(book.id)

    assert changed_book.is_favorite is False
    favorite_books.remove.assert_called_once_with(book)
    favorite_books.add.assert_not_called()


@pytest.mark.unit
def test_toggleFavorite_raises_error_for_missing_book(store):
    with pytest.raises(KeyError):
        store.toggleFavorite(99)
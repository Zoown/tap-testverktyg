class FavoriteBooks:
    def __init__(self):
        self._books = []

    @property
    def books(self):
        return list(self._books)

    def add(self, book):
        if book not in self._books:
            self._books.append(book)

    def remove(self, book):
        if book in self._books:
            self._books.remove(book)

    def __contains__(self, book):
        return book in self._books

    def __len__(self):
        return len(self._books)
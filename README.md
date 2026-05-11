# Läslistan - examination testverktyg

Det här projektet innehåller tester för Läslistan och en liten backend-del i Python som hanterar böcker och favoriter.

Webbsidan som testas med Playwright och behave:
https://tap-ht25-testverktyg.github.io/exam/

Jag har siktat på G-kraven. Därför finns tester och stories för Katalog, Lägg till bok och Mina böcker. Statistik-vyn ingår inte.

# Tester

Backend:

- `BookStore.addBook(author, title)` lägger till en bok med id, titel och författare.
- `BookStore.toggleFavorite(book_id)` markerar och avmarkerar en bok som favorit.
- `FavoriteBooks.add(book)` lägger till en favorit.
- `FavoriteBooks.remove(book)` tar bort en favorit.
- Integrationstesterna använder `BookStore` och `FavoriteBooks` tillsammans utan mockning.

Frontend:

- Katalogen visas när sidan öppnas.
- Det går att navigera mellan Katalog, Lägg till bok och Mina böcker.
- Det går att favoritmarkera och ångra en favoritmarkering.
- Mina böcker visar ett tomt läge från början och visar valda favoritböcker.
- Lägg till bok-formuläret kräver både titel och författare innan knappen blir aktiv.
- En ny bok kan läggas till och syns sedan i katalogen.

I CI körs både pytest och behave.
Browsern startar headless.

## Hur man startar projektet

Skapa först en lokal virtuell miljö i projektets rotmapp:
1. python -m venv .venv
2. .\.venv\Scripts\Activate.ps1
3. python -m pip install --upgrade pip
4. pip install -r requirements.txt
5. playwright install chromium

# Kommandon

Kör enhetstester:
pytest -m unit

Kör integrationstester:
pytest -m integration

Kör alla backendtester:
pytest

Kör frontend-testerna:
behave

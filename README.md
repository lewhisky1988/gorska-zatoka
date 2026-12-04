# Górska Zatoka – strona statyczna (bez CMS)

Czysty HTML + CSS + JavaScript. Bez WordPressa, bazy danych, PHP ani wtyczek.
Działa na każdym hostingu – wystarczy wgrać zawartość tego folderu przez FTP do katalogu głównego domeny (np. `public_html`).

## Struktura

```
index.html                 strona główna
nasza-oferta/index.html    Nasza oferta
galeria-zdjec/index.html   Galeria zdjęć
atrakcje/index.html        Atrakcje w okolicy
kontakt/index.html         Kontakt (formularz + mapa)
css/style.css              wygląd (kolory i fonty na górze pliku, sekcja :root)
js/main.js                 menu, slajdy, galeria, lightbox, formularz
js/galeria-dane.js         LISTA ZDJĘĆ GALERII
img/                       zdjęcia (ok. 2000 px)
img/thumbs/                miniatury (ok. 700 px)
build.py                   generator stron (opcjonalnie, patrz niżej)
```

Adresy są takie same jak na starym WordPressie (`/nasza-oferta/`, `/galeria-zdjec/`, `/atrakcje/`, `/kontakt/`), więc linki z Google i social mediów dalej działają.

## Jak zaktualizować

**Dodać zdjęcie do galerii**
1. Wgraj duże zdjęcie do `img/` (nazwa bez polskich znaków i spacji, np. `kajak-lato.jpg`).
2. Wgraj mniejszą wersję o tej samej nazwie do `img/thumbs/`.
3. W `js/galeria-dane.js` dopisz linijkę:
   `{ plik: "kajak-lato.jpg", opis: "Kajak na stawie", kat: "teren" },`
   Kategorie: `domki`, `wnetrza`, `teren`, `zima`, `chwile`.

**Zmienić tekst** – otwórz odpowiedni `index.html` w dowolnym edytorze i popraw tekst między znacznikami.
Jeśli zmiana dotyczy nagłówka/stopki (np. telefon), najwygodniej zmienić ją w `build.py`
(zmienne TEL, MAIL, ADR1 na górze) i uruchomić `python3 build.py` – wygeneruje wszystkie strony od nowa
(do folderu `site/` obok skryptu; skopiuj pliki HTML na miejsce).

**Po zmianie CSS lub JS** uruchom `python3 build.py` – linki dostaną nowy numer wersji (`?v=...`), inaczej przeglądarki pokażą starą wersję (hosting trzyma CSS/JS w pamięci przez rok).

**Zmienić zdjęcie na stronie głównej** – w `index.html` podmień nazwę pliku w `src="img/..."`.

**Formularz kontaktowy** – nie wymaga serwera: po kliknięciu „Wyślij zapytanie” otwiera program pocztowy gościa
z gotową wiadomością na adres z atrybutu `data-mail` w `kontakt/index.html`.

## Podgląd lokalny

Linki prowadzą do folderów (`nasza-oferta/`), dlatego do podglądu na komputerze uruchom w tym folderze:
`python3 -m http.server` i otwórz http://localhost:8000

## Wdrożenie (automatyczne)

Strona jest wgrywana przez SFTP na https://grzegorzlewicki.pl/gorskazatoka/ przez workflow
„Wgraj Górską Zatokę” w repo **kd-planer** (tam są sekrety FTP). Folder docelowy leży obok planera.
- Od razu po scaleniu PR: kd-planer → Actions → „Wgraj Górską Zatokę” → Run workflow.
- Samo: co godzinę w ciągu dnia sprawdza, czy w `main` jest nowa wersja (plik `.wdrozona-wersja` na serwerze).
Na serwerze nic nie jest usuwane. To repo musi być publiczne, żeby kd-planer mógł je pobrać.

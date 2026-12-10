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

**gorskazatoka.pl (strona docelowa):** każde scalenie pull requesta do `main` wgrywa stronę na serwer gorskazatoka.pl
(workflow `.github/workflows/wgraj-na-ftp.yml`, sekrety `FTP_SERWER`, `FTP_LOGIN`, `FTP_HASLO`, opcjonalnie `FTP_FOLDER` – domyślnie `public_html/`).
Stary WordPress leży w `public_html/stary-wp/` (zablokowany w `.htaccess`). Plik `serwer/htaccess` trafia na serwer jako `.htaccess`.
Ręcznie: Actions → „Wgraj stronę na FTP” → Run workflow (opcja „Tylko próba” niczego nie zmienia).

**Podgląd na grzegorzlewicki.pl/gorskazatoka/:** workflow „Wgraj Górską Zatokę” w repo kd-planer (sekrety FTP stamtąd),
strony jako index.php bez pamięci podręcznej serwera. Na serwerze nic nie jest usuwane.

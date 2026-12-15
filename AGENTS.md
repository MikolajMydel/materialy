# AGENTS.md

Instrukcja dla agenta AI (albo człowieka), który ma w tym repo tworzyć lub zmieniać materiały, albo zbudować coś takiego od zera dla innego tematu.

## Co to jest

Notatki pisane w jednym pliku Markdown, zamieniane jednym poleceniem na jedną samodzielną stronę HTML. Strona ma spis treści, pasek postępu, motyw jasny i ciemny, kolorowanie kodu, tabele z sortowaniem i schematy SVG, które zmieniają kolory razem z motywem. Bez frameworków i bez bibliotek JS.

| Plik             | Rola                                                                        |
| ---------------- | --------------------------------------------------------------------------- |
| `notatki.md`     | cała treść, jedyny plik, który się zwykle edytuje                           |
| `szablon.html`   | szablon pandoca: cały CSS i JS strony                                       |
| `svg-inline.lua` | filtr pandoca: wkleja pliki `.svg` do HTML zamiast `<img>`                  |
| `build.sh`       | wywołanie pandoca: `notatki.md` → `index.html`                              |
| `diagramy/*.svg` | schematy; `diagramy/wybor.py` generuje `wybor.svg`                          |
| `index.html`     | wynik budowania, commitowany, bo serwuje go GitHub Pages                    |
| `.nojekyll`      | wyłącza Jekylla na GitHub Pages (inaczej wysypuje się na `{{` w kodzie C++) |

## Budowanie

Wymagany pandoc 3.x (`brew install pandoc`).

```sh
./build.sh                                    # notatki.md -> index.html
python3 diagramy/wybor.py > diagramy/wybor.svg   # tylko po zmianie wybor.py, potem ./build.sh
```

Po każdej zmianie w `notatki.md`, `szablon.html` albo w `diagramy/` trzeba uruchomić `./build.sh` i commitować także `index.html`.

## Pisanie notatek

- Nagłówek YAML na górze: `title`, `subtitle`, `lang: pl`. Wartość z dwukropkiem bierz w cudzysłów, inaczej YAML się wysypie.
- `#` to część (nienumerowana), `##` to sekcja (automatyczny numer w plakietce), `###` to podsekcja. Spis treści bierze `#` i `##`.
- `{#id}` po nagłówku nadaje mu kotwicę, np. `# Widoki {#widoki}` i link `[tekst](#widoki)`.
- Podtytuł sekcji w osobnej linii: `## Tytuł [podtytuł]{.sub}`.
- Bloki specjalne (fenced divs pandoca):

```text
::: porownanie
::: plus
**Dobry do**

- ...
:::

::: minus
**Słaby do**

- ...
:::
:::

::: sortable
| Kontener | Szukanie |
|---|---|
| `map` | O(log n) |
:::

::: skip
**Znasz już X?** ... [Przejdź dalej ↓](#kotwica)
:::
```

- `<details><summary>...</summary> ... </details>` działa jako rozwijany blok.
- Sortowanie tabel rozpoznaje zapisy z mapy `RANK` w `szablon.html` (`O(1)`, `O(1)*`, `O(1) śr.`, `O(1)†`, `O(log n)`, `O(n)`, `—`) oraz liczbę gwiazdek `★`. Każdy inny zapis sortuje jak tekst; nowy zapis złożoności dopisz do `RANK`.
- Przykłady kodu: pełne programy, które się kompilują, a pod nimi blok „Wynik:” z prawdziwym wyjściem programu. Nie wpisuj wyniku z głowy, uruchom program.

## Konwersja własnych notatek

### Krok po kroku

1. Skopiuj do nowego katalogu `szablon.html`, `svg-inline.lua` i `build.sh` (opcjonalnie `.nojekyll`, jeśli strona ma iść na GitHub Pages).
2. Zapisz swoje notatki jako `notatki.md` w tym samym katalogu i popraw je według zasad poniżej.
3. Uruchom `./build.sh` i otwórz `index.html` w przeglądarce.
4. Przejrzyj spis treści: jeśli jest płaski albo ma za dużo poziomów, popraw poziomy nagłówków.

### Zasady pisania Markdowna

**Początek pliku**

- Tytuł i podtytuł strony idą do nagłówka YAML, a nie do `# Tytuł` na początku pliku:

  ```text
  ---
  title: Mój temat
  subtitle: "Krótki opis: co tu jest"
  lang: pl
  ---
  ```

  Jeśli notatki zaczynają się od `# Tytuł`, przenieś go do `title` i usuń z treści, inaczej tytuł pojawi się dwa razy.

**Nagłówki**

- Hierarchia: `#` to duża część materiału, `##` to sekcja, `###` to podsekcja. Nie przeskakuj poziomów (`#` od razu do `###`).
- Sekcje `##` dostają numer automatycznie. Nie wpisuj numerów ręcznie: `## Wstęp`, a nie `## 1. Wstęp`.
- Bez emoji i ozdobników w nagłówkach, bo trafiają do spisu treści.
- Zawsze miej przynajmniej jedną część `#`, nawet przy krótkim materiale. Spis treści traktuje najwyższy poziom jako części: przy samych `##` pokaże sekcje szarym stylem części i bez numerów.
- `####` i niższe działają, ale nie trafiają do spisu treści i nie mają osobnego stylu. Lepiej zamienić je na pogrubiony akapit.

**Tekst**

- Pojedynczy Enter nie łamie linii: kolejne wiersze sklejają się w jeden akapit. Nowy akapit to pusta linia. Wymuszone złamanie linii to `\` na końcu wiersza.
- Przed listą, tabelą, blokiem kodu i cytatem musi być pusta linia, inaczej pandoc potraktuje je jako zwykły tekst.
- Pogrubienie `**tak**` dostaje na stronie żółty zakreślacz. Używaj go oszczędnie, do najważniejszych pojęć.
- Kod w tekście: `` `std::vector` ``.

**Kod**

- Bloki kodu zawsze z nazwą języka: ` ```cpp `, ` ```python `, ` ```sh `. Bez niej kod nie zostanie pokolorowany.
- Wyjście programu jako ` ```text `.

**Tabele**

- Tylko tabele z kreskami (`| a | b |` z linią `|---|---|` pod nagłówkiem). Pierwszy wiersz to zawsze nagłówek.
- Tabela do sortowania kliknięciem: otocz ją `::: sortable` i `:::`. Sortowanie liczy złożoności z mapy `RANK` i gwiazdki `★`, resztę porównuje jak tekst.

**Obrazki i schematy**

- Ścieżki względne, obrazki w podkatalogu obok `notatki.md`, np. `![Opis](diagramy/schemat.svg)`.
- Opis w nawiasach kwadratowych zawsze wypełniaj: staje się podpisem pod obrazkiem i tekstem dla czytników ekranu.
- PNG i JPG działają, ale wyglądają tak samo w obu motywach. Tylko SVG zrobione według zasad z sekcji „Schematy SVG” zmienia kolory razem z motywem.

**Bloki specjalne** (opcjonalne, zwykły Markdown działa bez nich): `::: porownanie` z `::: plus` / `::: minus`, `::: sortable`, `::: skip`, podtytuł `[...]{.sub}`, `<details>`. Składnia jest w sekcji „Pisanie notatek”.

**Czego unikać**

- Złożonych wzorów matematycznych: szablon nie ładuje MathJaxa. Proste wzory w `$...$` (indeksy, potęgi, np. `$x^2$`) pandoc pokaże poprawnie, ale ułamki, sumy czy macierze rozjadą się. Zapisuj je słownie albo jako kod.
- Stylów wpisanych w HTML (`<span style="color:red">`, `<font>`): nie zmieniają się z motywem. Wyróżniaj pogrubieniem albo blokiem specjalnym.
- Składni specyficznej dla innych narzędzi: callouty Obsidiana (`> [!note]`), linki wiki (`[[strona]]`), admonitions z MkDocs (`!!! note`). Pandoc wyświetli je jako zwykły tekst. Zamień je na zwykłe linki, cytaty albo bloki `:::`.

## Szablon (`szablon.html`)

- Wszystkie kolory są zmiennymi CSS w `:root` (`--paper`, `--card`, `--ink`, `--muted`, `--line`, `--hot`, `--cool`, `--mark`…) i drugi raz w `@media (prefers-color-scheme: dark)`. Motyw wybiera system, przełącznika nie ma.
- Rozmiary są w `rem`, bazowa czcionka to 125%. Zmiana `font-size` na `html` skaluje całą stronę.
- W `<script>` szablonu każdy `$` musi być zapisany jako `$$`, bo pandoc traktuje `$...$` jako swoje zmienne (`$title$`, `$toc$`, `$body$`, `$highlighting-css$`).
- JS na dole szablonu: pasek postępu, podświetlanie bieżącej sekcji w spisie treści, sortowanie tabel, przesuwanie i przybliżanie schematów `.pan`.

## Schematy SVG

### Zasady

1. **Bez kolorów w pliku.** Żadnych `fill="#..."` ani `stroke="..."`. Każdy element dostaje klasę `dg-*`, a kolory są w CSS szablonu. Tylko wtedy schemat zmienia się razem z motywem.
2. **Wklejanie przez Markdown:** `![Opis schematu](diagramy/nazwa.svg)`. Filtr `svg-inline.lua` wkleja treść pliku do HTML (SVG w `<img>` nie widzi CSS strony) i dodaje `role="img"` oraz `aria-label` z opisu. Opis trafia też do podpisu pod schematem.
3. **Duży schemat** do przesuwania myszą i przybliżania: dopisz `{.pan}`, np. `![Opis](diagramy/wybor.svg){.pan}`. Taki plik powinien mieć atrybuty `width` i `height`, nie tylko `viewBox`.
4. **Zwykły schemat** ma tylko `viewBox` (np. `viewBox="0 0 680 230"`), bez `width`/`height`. CSS rozciąga go na szerokość kolumny, a tło, ramkę i zaokrąglenie dokłada reguła `figure svg`. Szerokość 680 jednostek dobrze pasuje do kolumny tekstu.
5. **Strzałki:** `marker-end="url(#dg-ah)"` (szara) albo `marker-end="url(#dg-ahk)"` (niebieska). Markery są zdefiniowane raz, w ukrytym `<svg>` na dole szablonu. Nie definiuj ich w plikach schematów.

### Klasy

| Klasa           | Do czego                                                    |
| --------------- | ----------------------------------------------------------- |
| `dg-c`          | zwykła komórka / prostokąt (tło strony, cienka ramka)       |
| `dg-h`          | wyróżniona komórka (pomarańczowa)                           |
| `dg-hf`         | przygaszona wyróżniona komórka (np. stary, zwolniony blok)  |
| `dg-k`          | komórka w kolorze akcentu (niebieska)                       |
| `dg-inv`        | odwrócona: kolor tekstu jako tło (np. START)                |
| `dg-box`        | romb / pudełko w schemacie blokowym                         |
| `dg-boxk`       | obramowanie bez wypełnienia, niebieskie (grupa elementów)   |
| `dg-frame`      | przerywana ramka (np. „stos”, „sterta”)                     |
| `dg-l`, `dg-lk` | linia szara / niebieska (`fill: none`)                      |
| `dg-t`          | tekst w czcionce mono, kolor tekstu                         |
| `dg-tw`         | tekst mono na wyróżnionej komórce (`dg-h`, `dg-k`)          |
| `dg-tinv`       | tekst na `dg-inv`                                           |
| `dg-tk`         | tekst mono w kolorze akcentu (kod, etykiety)                |
| `dg-tws`        | mniejszy tekst mono na wyróżnionej komórce                  |
| `dg-q`          | pytanie w rombie (zwykła czcionka, pogrubiona)              |
| `dg-m`          | drobny opis, przygaszony                                    |
| `dg-mh`         | drobny opis w kolorze akcentu (etykiety „tak”, tytuły grup) |

Nowa klasa: dopisz ją do bloku `.dg-*` w `szablon.html`, używając tylko zmiennych CSS.

### Jak liczyć współrzędne

- Ustal z góry stałe rozmiary elementów (np. komórka 36×44, romb 300×150, liść 190×44) i kładź elementy na siatce co stały krok: `x = x0 + i * krok`.
- Tekst środkuj atrybutami `text-anchor="middle" dominant-baseline="central"` i współrzędnymi środka kształtu.
- Linię kończ ok. 4 px przed krawędzią celu, żeby grot nie wchodził w ramkę.
- Szerokość tekstu szacuj: w czcionce mono znak ≈ 0,6 × rozmiar czcionki (15 px → ok. 9 px na znak). W zwykłej czcionce szacunek jest mniej dokładny, zostaw zapas.
- Romb zwęża się: na wysokości `dy` od środka ma szerokość `W * (1 - 2*|dy|/H)`. Tekst w kilku liniach potrzebuje dużo większego rombu, niż się wydaje.
- Schemat z wieloma powtarzalnymi elementami generuj skryptem zamiast wpisywać liczby ręcznie. Wzór: `diagramy/wybor.py` (funkcje `diamond()`, `leaf()`, `edge()`, pozycje mnożone przez skalę `KX`, `KY`, rozmiary kształtów w pikselach stałe).

### Sprawdzanie

Szacunki się mylą, więc po każdej zmianie obejrzyj wynik, najlepiej na zrzucie z przeglądarki bez okna:

```sh
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --disable-gpu \
  --hide-scrollbars --window-size=1440,1200 --virtual-time-budget=4000 \
  --screenshot=zrzut.png "file://$PWD/index.html"
```

Szukaj: tekstu wychodzącego poza kształt, linii przecinających inne elementy, etykiet nachodzących na strzałki. Sprawdź oba motywy. Uwaga: headless Chrome nie renderuje węziej niż 500 px, nawet przy mniejszym `--window-size`.

## Publikacja (GitHub Pages)

Repo publiczne, Pages z gałęzi `main`, katalog `/`. Plik `.nojekyll` musi zostać. Strona aktualizuje się minutę lub dwie po pushu.

## Od zera, bez tego repo

Najkrócej: skopiuj `szablon.html`, `svg-inline.lua` i `build.sh`, napisz własne `notatki.md` i uruchom `./build.sh`. Jeśli budujesz od nowa, odtwórz te elementy:

1. pandoc z własnym szablonem HTML (`--standalone --template`), `--toc`, kolorowaniem kodu i filtrem Lua wklejającym SVG,
2. kolory jako zmienne CSS z drugim zestawem w `prefers-color-scheme: dark`,
3. schematy SVG z klasami zamiast kolorów, wklejane do HTML,
4. jeden samodzielny `index.html` jako wynik, gotowy do GitHub Pages.

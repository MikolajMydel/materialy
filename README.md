# Kontenery i widoki

Materiały do tematu „Kontenery i widoki” (C++). Strona: https://mikolajmydel.github.io/materialy/

Całość to jeden plik Markdown (`notatki.md`), z którego skrypt robi jedną stronę HTML (`index.html`) ze spisem treści, motywem jasnym i ciemnym, kolorowaniem kodu i schematami.

## Jak zrobić taką stronę ze swoich notatek

1. Zainstaluj pandoca w wersji 3: na Macu `brew install pandoc`, na Windowsie instalator z https://pandoc.org.
2. Skopiuj do swojego katalogu trzy pliki: `szablon.html`, `svg-inline.lua`, `build.sh`.
3. Zapisz notatki jako `notatki.md` i dodaj na samej górze:

   ```text
   ---
   title: Mój temat
   subtitle: "Krótki opis"
   lang: pl
   ---
   ```

4. Uruchom `./build.sh` (na Windowsie w Git Bash albo WSL) i otwórz `index.html` w przeglądarce.

## Najważniejsze zasady pisania

- `#` to część materiału, `##` sekcja, `###` podsekcja. Miej przynajmniej jedną część `#`.
- Nie numeruj sekcji ręcznie, strona robi to sama.
- Pusta linia oddziela akapity. Przed listą, tabelą i blokiem kodu też musi być pusta linia.
- Bloki kodu z nazwą języka: ` ```cpp `, ` ```python `.
- Bez kolorów wpisanych w HTML i bez składni z Obsidiana czy MkDocs.

Pełna lista zasad i bloków specjalnych (karty „dobry do / słaby do”, tabele z sortowaniem): [`AGENTS.md`](AGENTS.md), sekcje „Pisanie notatek” i „Konwersja własnych notatek”.

## Schematy

Schemat wstawiasz jak zwykły obrazek:

```markdown
![Opis schematu](diagramy/moj-schemat.svg)
```

Opis w nawiasach kwadratowych staje się podpisem pod schematem. Duży schemat, który ma się dać przeciągać myszą i przybliżać, dostaje dopisek `{.pan}`:

```markdown
![Opis schematu](diagramy/duzy-schemat.svg){.pan}
```

Przy budowaniu pliki `.svg` są wklejane do strony, więc gotowy `index.html` działa bez katalogu `diagramy/`.

**Obrazki PNG i JPG** też działają, ale wyglądają tak samo w jasnym i ciemnym motywie.

**Własne SVG w stylu strony** (zmieniające kolory z motywem) muszą używać klas `dg-*` zamiast kolorów. Najprościej wygenerować je z AI, gotowy prompt jest w [`PROMPT-DIAGRAM.md`](PROMPT-DIAGRAM.md). Zasady dla ręcznego rysowania i lista klas: [`AGENTS.md`](AGENTS.md), sekcja „Schematy SVG”.

Po dodaniu schematu uruchom `./build.sh` i obejrzyj go w obu motywach. Gdy tekst wychodzi poza kształt albo linie na siebie nachodzą, opisz to AI i poproś o poprawkę.

## Publikacja na GitHub Pages

Wrzuć pliki do publicznego repo razem z `index.html` i pustym plikiem `.nojekyll`, a w ustawieniach repo włącz Pages z gałęzi `main`, katalog `/`. Po każdej zmianie uruchom `./build.sh` i wypchnij także `index.html`.

# Prompt do generowania schematów

Skopiuj prompt poniżej do dowolnego czatu AI (Claude, ChatGPT itp.) i w ostatniej linijce opisz swój schemat. Wynik zapisz jako plik `.svg` w katalogu `diagramy/` i wstaw do notatek: `![Opis](diagramy/plik.svg)`.

Jeśli masz już jakiś schemat z tego repo, wklej go pod promptem jako wzór. AI lepiej trzyma styl, gdy widzi przykład.

---

```text
Napisz plik SVG ze schematem do strony z notatkami. Strona ma własny CSS i motyw jasny oraz ciemny,
więc SVG musi spełniać te zasady:

1. Żadnych kolorów w pliku: bez atrybutów fill, stroke, style i bez <style>. Każdy element dostaje
   tylko klasę z listy poniżej, kolory nada mu CSS strony.
2. Tylko atrybut viewBox, szerokość 680, wysokość dopasowana do treści (np. viewBox="0 0 680 240).
   Bez width i height. Zostaw ok. 20 jednostek marginesu przy krawędziach.
3. Strzałki: zwykłe linie (<path> albo <line>) z klasą dg-l lub dg-lk i atrybutem
   marker-end="url(#dg-ah)" (szara) albo marker-end="url(#dg-ahk)" (niebieska).
   Markerów NIE definiuj, są już na stronie. Linię kończ ok. 4 jednostki przed celem.
4. Tekst środkuj: text-anchor="middle" dominant-baseline="central", współrzędne środka kształtu.
   Czcionka mono ma 15 px, znak zajmuje ok. 9 px szerokości. Kształt musi być szerszy niż tekst.
5. Używaj zaokrągleń rx="6" do rx="12" przy prostokątach. Znaki < > & w tekście zapisuj jako
   &lt; &gt; &amp;.
6. Odpowiedz samym kodem SVG, bez komentarzy w pliku.

Dostępne klasy:
- dg-c      zwykły prostokąt/komórka (tło strony, cienka ramka)
- dg-h      wyróżniona komórka (pomarańczowa)
- dg-hf     przygaszona wyróżniona komórka (np. coś starego, usuniętego)
- dg-k      komórka w kolorze akcentu (niebieska)
- dg-inv    odwrócona komórka (np. START)
- dg-box    romb lub pudełko w schemacie blokowym
- dg-boxk   obramowanie bez wypełnienia, niebieskie (grupa elementów)
- dg-frame  przerywana ramka (np. obszar „stos”, „sterta”)
- dg-l      linia szara;  dg-lk  linia niebieska
- dg-t      tekst mono na zwykłej komórce
- dg-tw     tekst mono na komórce dg-h lub dg-k
- dg-tinv   tekst na komórce dg-inv
- dg-tk     tekst mono w kolorze akcentu (kod, etykiety)
- dg-tws    mniejszy tekst mono na komórce dg-h lub dg-k
- dg-q      pytanie w rombie (zwykła czcionka, pogrubiona, 14 px)
- dg-m      drobny opis, przygaszony (13 px)
- dg-mh     drobny opis w kolorze akcentu (etykiety „tak”/„nie”, tytuły grup)

Schemat ma pokazywać: <OPISZ TUTAJ, CO MA BYĆ NA SCHEMACIE>
```

---

**Przykładowy opis do ostatniej linijki:**

> std::vector jako trzy wskaźniki (begin, end, end_of_storage) nad ciągłym blokiem 8 komórek, z czego 5 zajętych (pomarańczowe). Pod spodem drugi rząd: co się dzieje przy push_back, gdy size == capacity: stary blok przygaszony, strzałka do nowego, dwa razy większego bloku.

**Duży schemat blokowy** (np. drzewo decyzji z wieloma rombami): dopisz do promptu „To duży schemat do przesuwania myszą: zamiast samego viewBox podaj też width i height równe jego wymiarom”, a w notatkach wstaw go z dopiskiem `{.pan}`.

**Gdy coś nie pasuje**, opisz to konkretnie, np. „napis w rombie »Często wstawiasz w środku?« wychodzi poza krawędzie, powiększ romby i rozsuń je”. Zwykle wystarczą 2–3 takie poprawki.

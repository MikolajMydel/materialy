---
title: Kontenery i widoki
subtitle: "Najpierw krótkie przypomnienie kontenerów, potem właściwy materiał: widoki"
lang: pl
---

::: skip
**Znasz już kontenery?** Pierwsze dwie części to tylko przypomnienie: rodzaje kontenerów, złożoność,
jak który działa w środku i kiedy go użyć. Jeśli to dla Ciebie nic nowego, przejdź od razu do
właściwego materiału.

[Przejdź do widoków ↓](#widoki)
:::

# Przypomnienie: kontenery w pigułce

Kontener to obiekt, który **jest właścicielem** swoich elementów: tworzy je, przechowuje i niszczy.
Wszystkie kontenery biblioteki standardowej robią to samo (trzymają elementy), ale różnią się
**układem w pamięci**. Z układu wynika wszystko inne: szybkość dostępu, koszt wstawiania, to, czy
iteratory przetrwają modyfikację, i jak dobrze kontener współpracuje z pamięcią podręczną procesora.

Kontenery dzielą się na trzy rodziny:

| Rodzina | Kontenery | Jak ułożone są elementy |
|---|---|---|
| sekwencyjne | `array`, `vector`, `deque`, `list`, `forward_list` | w kolejności, w jakiej je wstawiłeś |
| asocjacyjne | `set`, `map`, `multiset`, `multimap`, `flat_set`, `flat_map` | posortowane po kluczu |
| nieuporządkowane | `unordered_set`, `unordered_map` (+ `multi`) | według skrótu (*hash*) klucza |

Do tego **adaptery** (`stack`, `queue`, `priority_queue`). To nie osobne struktury, tylko ograniczony
interfejs nałożony na jeden z powyższych kontenerów.

## Złożoność operacji

Kliknij nagłówek kolumny, aby posortować. `O(1)*` oznacza *zamortyzowane* O(1): zwykle natychmiast,
czasem kosztowna realokacja. `†`: gdy masz już iterator wskazujący miejsce.

### Kontenery sekwencyjne

::: sortable
| Kontener | Dostęp `[i]` | Wstaw na początku | Wstaw na końcu | Wstaw w środku | Szukanie wartości | Pamięć ciągła |
|---|---|---|---|---|---|---|
| `array` | O(1) | — | — | — | O(n) | tak |
| `vector` | O(1) | O(n) | O(1)* | O(n) | O(n) | tak |
| `deque` | O(1) | O(1) | O(1) | O(n) | O(n) | nie |
| `list` | — | O(1) | O(1) | O(1)† | O(n) | nie |
| `forward_list` | — | O(1) | — | O(1)† | O(n) | nie |
:::

### Kontenery asocjacyjne i nieuporządkowane

::: sortable
| Kontener | Szukanie | Wstawienie | Usunięcie | Najgorszy przypadek | Kolejność przy iteracji |
|---|---|---|---|---|---|
| `set` / `map` | O(log n) | O(log n) | O(log n) | O(log n) | posortowana |
| `unordered_set` / `unordered_map` | O(1) śr. | O(1) śr. | O(1) śr. | O(n) | dowolna |
| `flat_set` / `flat_map` | O(log n) | O(n) | O(n) | O(n) | posortowana |
:::

## Mocne i słabe strony

Złożoność to nie wszystko. Ta tabela ocenia, jak kontener zachowuje się **w praktyce**
(★★★ świetnie, ★☆☆ słabo, „—” nie dotyczy). Posortuj po kolumnie, która jest dla Ciebie ważna.

### Sekwencyjne

::: sortable
| Kontener | Szybkość iteracji | Mały narzut pamięci | Stabilne iteratory | Operacje na początku | Wstawianie w środku |
|---|---|---|---|---|---|
| `array` | ★★★ | ★★★ | ★★★ | — | — |
| `vector` | ★★★ | ★★☆ | ★☆☆ | ★☆☆ | ★☆☆ |
| `deque` | ★★☆ | ★★☆ | ★★☆ | ★★★ | ★☆☆ |
| `list` | ★☆☆ | ★☆☆ | ★★★ | ★★★ | ★★★ |
| `forward_list` | ★☆☆ | ★★☆ | ★★★ | ★★★ | ★★★ |
:::

### Asocjacyjne uporządkowane

::: sortable
| Kontener | Szybkość iteracji | Mały narzut pamięci | Stabilne iteratory | Wstawianie | Szukanie | Zapytania zakresowe |
|---|---|---|---|---|---|---|
| `map` / `set` | ★☆☆ | ★☆☆ | ★★★ | ★★☆ | ★★☆ | ★★★ |
| `multimap` / `multiset` | ★☆☆ | ★☆☆ | ★★★ | ★★☆ | ★★☆ | ★★★ |
| `flat_map` / `flat_set` | ★★★ | ★★★ | ★☆☆ | ★☆☆ | ★★☆ | ★★★ |
:::

### Nieuporządkowane

::: sortable
| Kontener | Szybkość iteracji | Mały narzut pamięci | Stabilne iteratory | Wstawianie | Szukanie | Zapytania zakresowe |
|---|---|---|---|---|---|---|
| `unordered_map` / `unordered_set` | ★☆☆ | ★☆☆ | ★★☆ | ★★★ | ★★★ | — |
| `unordered_multimap` / `unordered_multiset` | ★☆☆ | ★☆☆ | ★★☆ | ★★★ | ★★★ | — |
:::

**Szybkość iteracji** zależy od tego, czy elementy leżą obok siebie. Procesor nie czyta pojedynczych
bajtów, tylko całe linie pamięci podręcznej (zwykle 64 B) i zgaduje, co przeczytasz za chwilę.
Przy pamięci ciągłej zgaduje dobrze; przy węzłach rozrzuconych po stercie prawie nigdy.

## Kiedy iteratory przestają być ważne

Unieważniony iterator, wskaźnik albo referencja to najczęstsze źródło niezdefiniowanego zachowania
przy pracy z kontenerami. Program często „działa”, dopóki dane są małe.

::: sortable
| Kontener | Po wstawieniu | Po usunięciu |
|---|---|---|
| `vector` | wszystkie, jeśli była realokacja; inaczej od miejsca wstawienia | od miejsca usunięcia do końca |
| `deque` | na końcach: wszystkie iteratory, **referencje zostają**; w środku: wszystko | na końcach: tylko usunięte (i `end()`); w środku: wszystko |
| `list` / `forward_list` | żadne | tylko usunięte |
| `map` / `set` | żadne | tylko usunięte |
| `unordered_map` / `unordered_set` | wszystkie iteratory przy *rehash*, **referencje zostają** | tylko usunięte |
| `flat_map` / `flat_set` | wszystkie | wszystkie |
:::

## Jak wybrać

Zacznij od **START** i odpowiadaj na pytania w rombach. Schemat jest duży: **przeciągaj go myszą**,
a przyciskami w rogu (albo ⌘/Ctrl + kółko) przybliżaj i oddalaj.

![Schemat blokowy: jak wybrać kontener](diagramy/wybor.svg){.pan}

<details>
<summary>Dlaczego `vector` wygrywa nawet tam, gdzie teoretycznie nie powinien?</summary>

Wstawianie w środek `vector` to O(n), w `list` O(1). Ale żeby wstawić coś w środek listy, najpierw
trzeba **znaleźć** to miejsce, a to O(n) skakania po węzłach rozrzuconych w pamięci. W `vector`
wyszukanie jest szybkie (pamięć ciągła), a przesunięcie elementów to jedno `memmove` na ciągłym bloku.
Dla typowych rozmiarów (do dziesiątek tysięcy elementów) `vector` jest szybszy. Pokazywał to m.in.
Bjarne Stroustrup w wykładzie [*„Why you should avoid Linked Lists”*](https://www.youtube.com/watch?v=YQs6IC-vgmo)
(fragment keynote z GoingNative 2012).

Uwaga: ten benchmark mierzy „znajdź miejsce + wstaw”, a nie samo wstawianie. Stroustrup sam później
dopisał, że nie chodzi o to, żeby list nigdy nie używać. Zobacz jego
[„Are lists evil?”](https://isocpp.org/blog/2014/06/stroustrup-lists).

</details>

# Przypomnienie: każdy kontener z bliska

## `std::vector`

Dynamiczna tablica: elementy leżą **jeden za drugim** w jednym bloku pamięci na stercie.

### Jak działa w środku

`vector` trzyma trzy wskaźniki: początek danych, koniec zajętej części (`size`) i koniec zarezerwowanej
części (`capacity`).

![vector: trzy wskaźniki na jeden ciągły blok, a przy braku miejsca przeprowadzka do większego](diagramy/vector.svg)

Gdy `size == capacity`, a dokładasz element, `vector` alokuje **nowy, większy blok** (zwykle 1,5–2×),
przenosi do niego elementy i zwalnia stary. Dlatego `push_back` jest *zamortyzowanie* O(1): rzadkie
drogie realokacje rozkładają się na wiele tanich wstawień. Dlatego też realokacja **unieważnia
wszystkie iteratory i referencje**, bo elementy zmieniają adres.

::: porownanie
::: plus
**Dobry do**

- domyślnego przechowywania czegokolwiek,
- szybkiej iteracji i dostępu po indeksie,
- dokładania na końcu,
- przekazywania do API w C (`data()` to zwykła tablica),
- sortowania i wyszukiwania binarnego.
:::

::: minus
**Słaby do**

- wstawiania i usuwania na początku lub w środku przy dużych danych,
- trzymania wskaźników do elementów, gdy kontener rośnie,
- typów drogich w przenoszeniu bez `noexcept` konstruktora przenoszącego.
:::
:::

```cpp
std::vector<int> v;
v.reserve(1000);          // jedna alokacja z góry — zero realokacji w pętli
for (int i = 0; i < 1000; ++i)
    v.push_back(i);

int* p = &v[0];
v.push_back(42);          // może realokować → p wisi!
```

<details>
<summary>Pułapka: `std::vector<bool>`</summary>

`vector<bool>` to specjalizacja, która pakuje elementy po jednym bicie. `v[0]` nie zwraca `bool&`,
tylko obiekt-pośrednik, więc `bool& b = v[0];` się nie skompiluje, a `auto x = v[0];` nie jest kopią.
Gdy potrzebujesz prawdziwego kontenera wartości logicznych, użyj `vector<char>` albo `std::bitset`.

</details>

## `std::array`

Tablica o **stałym rozmiarze**, znanym w czasie kompilacji. Cienkie opakowanie na zwykłą tablicę C.

### Jak działa w środku

`std::array<int, 4>` to po prostu struktura z polem `int[4]`. Nie ma żadnej alokacji: elementy są
tam, gdzie sam obiekt (na stosie, w innym obiekcie, w pamięci statycznej). Rozmiar jest **częścią
typu**: `array<int, 3>` i `array<int, 4>` to różne typy.

![array: elementy wewnątrz obiektu, bez alokacji](diagramy/array.svg)

::: porownanie
::: plus
**Dobry do**

- małych zbiorów o znanym rozmiarze (współrzędne, macierz 3×3, tablica przeglądowa),
- obliczeń `constexpr`,
- zastąpienia tablicy C: zna swój rozmiar, da się go skopiować i zwrócić z funkcji.
:::

::: minus
**Słaby do**

- danych, których liczba zmienia się w czasie działania,
- dużych rozmiarów na stosie (ryzyko przepełnienia stosu),
- przenoszenia: `move` kopiuje element po elemencie, O(n).
:::
:::

```cpp
constexpr std::array<int, 4> kwadraty{0, 1, 4, 9};
static_assert(kwadraty.size() == 4);   // rozmiar znany kompilatorowi
```

## `std::deque`

Kolejka dwustronna (*double-ended queue*): szybkie wstawianie i na początku, i na końcu, plus dostęp
po indeksie.

### Jak działa w środku

`deque` to **tablica wskaźników na bloki** stałej wielkości. Elementy w jednym bloku leżą obok siebie,
ale bloki są rozrzucone po pamięci.

![deque: mapa wskaźników na bloki stałej wielkości](diagramy/deque.svg)

Dodanie elementu na początku lub na końcu to wpisanie go do skrajnego bloku albo dołożenie nowego bloku.
**Istniejące elementy się nie przesuwają**, więc referencje do nich zostają ważne (iteratory już nie,
bo mapa bloków mogła się zmienić). Dostęp `d[i]` to dwa skoki: do mapy, potem do bloku. To wciąż O(1),
ale wolniej niż w `vector`.

::: porownanie
::: plus
**Dobry do**

- kolejek FIFO i buforów, gdzie dokłada się z jednej strony, a zdejmuje z drugiej,
- dużych kolekcji, które rosną, bo nie ma jednej wielkiej realokacji z kopiowaniem wszystkiego,
- sytuacji, gdy referencje do elementów muszą przetrwać dokładanie na końcach.
:::

::: minus
**Słaby do**

- wstawiania w środku,
- współpracy z API wymagającym ciągłej pamięci (nie ma `data()`),
- bardzo małych kolekcji, bo nawet pusty `deque` alokuje pamięć na mapę i blok.
:::
:::

## `std::list`

Lista dwukierunkowa: każdy element to osobny **węzeł** na stercie ze wskaźnikami na sąsiadów.

### Jak działa w środku

![list: węzły połączone wskaźnikami w obie strony](diagramy/list.svg)

Wstawienie lub usunięcie to przepięcie dwóch wskaźników. To O(1) i **żaden inny element się nie rusza**,
więc iteratory do pozostałych elementów zawsze zostają ważne. Ceną jest jedna alokacja na element,
dwa wskaźniki narzutu (16 B na 64-bitowym systemie) i elementy rozrzucone po pamięci.

::: porownanie
::: plus
**Dobry do**

- przenoszenia elementów lub fragmentów między listami bez kopiowania (`splice`),
- trzymania iteratorów do elementów przez długi czas (np. kolejność w cache LRU),
- częstego wstawiania i usuwania, gdy **już masz** iterator do miejsca.
:::

::: minus
**Słaby do**

- iteracji i wyszukiwania, bo każdy krok to potencjalny *cache miss*,
- dostępu po indeksie (nie ma `[]`),
- małych typów (`list<int>`: 4 B danych, 16 B wskaźników + narzut alokatora).
:::
:::

```cpp
std::list<int> a{1, 2, 3}, b{10, 20};
a.splice(std::next(a.begin()), b);   // a = 1 10 20 2 3, b puste — nic nie skopiowano
a.sort();                            // std::sort nie zadziała: wymaga dostępu swobodnego
```

## `std::forward_list`

Lista jednokierunkowa: wersja `list` z jednym wskaźnikiem w węźle.

### Jak działa w środku

Węzeł zna tylko **następnika**, więc nie da się cofnąć ani wstawić elementu *przed* danym miejscem.
Dlatego interfejs ma `insert_after` / `erase_after` i specjalny iterator `before_begin()`. Celowo nie
ma `size()`, bo utrzymywanie licznika kosztowałoby pamięć, a ten kontener istnieje po to, żeby być
minimalny.

![forward_list: jeden wskaźnik na węzeł i sztuczny węzeł przed początkiem](diagramy/forward_list.svg)

::: porownanie
::: plus
**Dobry do**

- bardzo wielu krótkich list (np. kubełki własnej tablicy haszującej),
- sytuacji, gdzie liczy się każdy bajt narzutu.
:::

::: minus
**Słaby do**

- większości zastosowań: interfejs jest niewygodny, a problemy z pamięcią te same co w `list`.
:::
:::

## `std::map` i `std::set`

Uporządkowane kontenery asocjacyjne: `set` przechowuje unikalne klucze, `map` pary klucz → wartość.
Wersje `multi` pozwalają na powtórzenia kluczy.

### Jak działa w środku

W praktyce każda implementacja to **drzewo czerwono-czarne**, czyli samorównoważące się drzewo BST.
Wysokość drzewa to zawsze O(log n), więc szukanie, wstawianie i usuwanie też. Każdy element to węzeł
z trzema wskaźnikami (rodzic, lewe, prawe dziecko) i kolorem.

![map / set: drzewo czerwono-czarne, iteracja zawsze w kolejności kluczy](diagramy/map.svg)

Iteracja idzie w porządku *in-order*, więc elementy zawsze wychodzą **posortowane**. Klucz w węźle
jest `const`, bo zmiana klucza zepsułaby uporządkowanie drzewa.

::: porownanie
::: plus
**Dobry do**

- słowników, w których liczy się kolejność kluczy,
- zapytań zakresowych: `lower_bound`, `upper_bound`, „wszystko od 10 do 20”,
- stabilnych iteratorów: wstawianie niczego nie unieważnia,
- kluczy, które da się porównać, ale trudno zhaszować.
:::

::: minus
**Słaby do**

- czystego wyszukiwania, gdy kolejność nie ma znaczenia (`unordered_map` jest szybszy),
- iteracji, bo węzły są rozrzucone po pamięci,
- dużej liczby małych elementów (duży narzut na węzeł).
:::
:::

```cpp
std::map<std::string, int> oceny{{"Ala", 5}, {"Ola", 4}};
oceny["Ewa"];                 // UWAGA: [] wstawia Ewa → 0, gdy klucza nie ma
if (oceny.contains("Jan"))    // C++20 — sprawdzenie bez wstawiania
    std::cout << oceny.at("Jan");   // at() rzuca wyjątek zamiast wstawiać
```

## `std::unordered_map` i `std::unordered_set`

Tablice haszujące: klucz przechodzi przez funkcję skrótu, która wskazuje **kubełek**, w którym
element leży.

### Jak działa w środku

![unordered_map: funkcja skrótu wskazuje kubełek, kolizje lądują na liście](diagramy/unordered_map.svg)

`hash(klucz) % liczba_kubełków` daje numer kubełka w O(1). W kubełku elementy tworzą listę, więc
przy wielu kolizjach wyszukiwanie degeneruje się do O(n). Gdy średnio na kubełek przypada więcej niż
`max_load_factor()` elementów (domyślnie 1), tablica się powiększa i wszystko jest **przehaszowane**
(*rehash*). Iteratory tracą wtedy ważność, ale węzły się nie przesuwają, więc referencje zostają.

::: porownanie
::: plus
**Dobry do**

- szybkiego wyszukiwania po kluczu, gdy kolejność jest obojętna,
- zliczania (`licznik[słowo]++`), deduplikacji, cache'owania wyników,
- dużych słowników z częstymi zapytaniami.
:::

::: minus
**Słaby do**

- kluczy bez dobrej funkcji haszującej (własne typy wymagają `std::hash` i `==`),
- iteracji w przewidywalnej kolejności,
- gwarancji czasu: pojedyncza operacja może trafić na *rehash* albo złośliwe kolizje.
:::
:::

```cpp
std::unordered_map<std::string, int> licznik;
licznik.reserve(10'000);           // z góry odpowiednio dużo kubełków — brak rehash
for (const auto& slowo : slowa)
    ++licznik[slowo];              // tu [] i domyślne 0 są dokładnie tym, czego chcemy
```

## `std::flat_map` i `std::flat_set` (C++23)

Uporządkowane kontenery asocjacyjne z interfejsem jak `map` / `set`, ale zbudowane na
**posortowanych wektorach** zamiast drzewa.

### Jak działa w środku

`flat_map` trzyma dwa osobne kontenery (domyślnie `vector`): jeden z kluczami, drugi z wartościami,
oba posortowane według klucza. Szukanie to wyszukiwanie binarne: O(log n) jak w `map`, ale na ciągłej
pamięci, więc w praktyce szybsze. Wstawienie wymaga przesunięcia elementów, więc kosztuje O(n).

![flat_map: dwa posortowane wektory zamiast drzewa](diagramy/flat_map.svg)

::: porownanie
::: plus
**Dobry do**

- danych budowanych raz i potem wielokrotnie odczytywanych (konfiguracja, słowniki, tablice symboli),
- szybkiej iteracji w kolejności kluczy,
- oszczędzania pamięci, bo nie ma narzutu na węzły.
:::

::: minus
**Słaby do**

- częstego wstawiania i usuwania,
- trzymania iteratorów lub referencji, bo każda modyfikacja może je unieważnić,
- starszych kompilatorów: to nowość, więc sprawdź wsparcie w swojej bibliotece standardowej.
:::
:::

## Adaptery: `stack`, `queue`, `priority_queue`

Adapter nie jest nową strukturą danych. To **ograniczony interfejs** nałożony na istniejący kontener.
Ogranicza, co wolno zrobić, i dzięki temu kod jasno mówi, do czego służy kolekcja.

### Jak działają w środku

![stack, queue i priority_queue: co widać z zewnątrz](diagramy/adaptery.svg)

| Adapter | Domyślny kontener | Operacje | Uwagi |
|---|---|---|---|
| `stack` | `deque` | `push`, `pop`, `top` | LIFO: ostatni wchodzi, pierwszy wychodzi |
| `queue` | `deque` | `push`, `pop`, `front`, `back` | FIFO: pierwszy wchodzi, pierwszy wychodzi |
| `priority_queue` | `vector` | `push`, `pop`, `top` | kopiec: `top` to element o najwyższym priorytecie |

`priority_queue` układa elementy wektora w **kopiec binarny** (`std::make_heap` / `push_heap` /
`pop_heap`): `top()` w O(1), `push` i `pop` w O(log n). Na górze jest element o najwyższym priorytecie
**według komparatora**. Z domyślnym `std::less<>` to element największy, z `std::greater<>` najmniejszy,
a własny komparator może układać np. zadania po terminie.

::: porownanie
::: plus
**Dobre do**

- wyrażenia intencji: `stack` od razu mówi „tylko z góry”,
- algorytmów: DFS (`stack`), BFS (`queue`), Dijkstra i harmonogramy (`priority_queue`).
:::

::: minus
**Słabe do**

- czegokolwiek poza swoim interfejsem: nie da się po nich iterować ani zajrzeć do środka,
- `priority_queue`: zmiany priorytetu elementu, który już jest w kolejce.
:::
:::

```cpp
// najmniejszy na górze — np. zadania o najwcześniejszym terminie
std::priority_queue<int, std::vector<int>, std::greater<>> terminy;
terminy.push(30); terminy.push(10); terminy.push(20);
terminy.top();   // 10
```

# Widoki {#widoki}

## Czym jest widok

Kontener przechowuje elementy u siebie. **Widok przechowuje tylko informację, gdzie elementy są**,
a czasem też, co z nimi zrobić przy odczycie. Sam niczego nie alokuje, więc kopiuje się go za darmo.

Kontener to mieszkanie, widok to adres zapisany na kartce. Kartkę możesz skserować
i rozdać komu chcesz, ale gdy budynek zostanie zburzony, adres prowadzi donikąd. Przy pracy
z widokami trzeba więc pilnować, żeby „budynek” stał dłużej niż „kartka”.

| | Kontener | Widok |
|---|---|---|
| Gdzie są elementy | w nim samym | gdzie indziej |
| Kopia obiektu | kopiuje wszystkie elementy | kopiuje wskaźnik (i ewentualnie przepis) |
| Po zniszczeniu źródła | — | **nieważny**, użycie to niezdefiniowane zachowanie |
| Typowe użycie | przechowywanie danych | parametr funkcji, przetwarzanie „w locie” |

W bibliotece standardowej spotkasz trzy rodzaje widoków:

| Rodzaj | Przykłady | Co robi |
|---|---|---|
| okno na ciągłą pamięć | `string_view`, `span`, `mdspan` (C++23) | pokazuje fragment cudzej tablicy |
| adapter zakresu | `views::filter`, `views::transform`, `views::take`… | przekształca elementy dopiero przy odczycie |
| fabryka | `views::iota`, `views::single`, `views::istream` | wytwarza elementy, których nigdzie nie ma |

### Jakie problemy rozwiązują widoki?

1. **Kopiowanie przy przekazywaniu.** Funkcja z parametrem `const std::string&` wywołana z literałem
   albo z fragmentem napisu i tak musi najpierw zbudować tymczasowy `std::string`, często z alokacją.
   `string_view` przyjmuje te dane bez żadnej kopii.
2. **Ta sama funkcja w kilku wersjach.** Suma elementów dla `vector<int>`, `array<int, N>` i `int[]`
   to trzy przeciążenia albo szablon. Z `span<const int>` wystarczy jedna zwykła funkcja.
3. **Tymczasowe kontenery w obróbce danych.** „Odfiltruj, przelicz, weź pierwsze pięć” w stylu pętli
   oznacza zwykle pomocniczy `vector` po każdym kroku. Potok widoków robi to samo w jednym przejściu,
   bez pośrednich kopii, i kończy pracę, gdy ma już pięć wyników.

## Widoki na ciągłą pamięć [`std::string_view` i `std::span`]{.sub}

### `std::string_view` (C++17)

`string_view` to dwie liczby: adres pierwszego znaku i liczba znaków. Daje wygodne metody do czytania
tekstu (`find`, `substr`, `starts_with`, `ends_with`, dwie ostatnie od C++20), ale żadnej do
zmieniania go. `substr` nie tworzy nowego napisu, tylko nowy, węższy widok, więc kosztuje O(1).

![string_view: wskaźnik i długość nałożone na cudzy bufor znaków](diagramy/string_view.svg)

Przykład: wyciągamy poziom ważności z linii logu. Ta sama funkcja przyjmuje `std::string`, `const char*`
i literał, i w żadnym przypadku nie kopiuje tekstu.

```cpp
#include <iostream>
#include <string>
#include <string_view>

// Poziom logu to pierwsze słowo po dacie: "2026-12-11 ERROR dysk pelny"
std::string_view level(std::string_view line) {
    line.remove_prefix(line.find(' ') + 1);        // zjadamy datę
    return line.substr(0, line.find(' '));         // do następnej spacji
}

bool is_error(std::string_view line) { return level(line) == "ERROR"; }

int main() {
    std::string from_file = "2026-12-11 ERROR dysk pelny";
    const char* from_c_api = "2026-12-11 INFO start";

    std::cout << level(from_file) << '\n'                       // std::string
              << level(from_c_api) << '\n'                      // const char*
              << level("2026-12-12 WARN wolno") << '\n';        // literał
    std::cout << std::boolalpha << is_error(from_file) << '\n';
    std::cout << from_file << '\n';                             // oryginał nietknięty
}
```

Wynik:

```text
ERROR
INFO
WARN
true
2026-12-11 ERROR dysk pelny
```

::: porownanie
::: plus
**Dobry do**

- parametrów funkcji, które tylko czytają tekst,
- cięcia napisu na kawałki bez kopiowania,
- jednego interfejsu dla `std::string`, `const char*` i literałów.

Przekazuj go przez wartość: ma 16 bajtów i mieści się w dwóch rejestrach.
:::

::: minus
**Słaby do**

- pól w klasach, bo tekst, na który wskazuje, musi żyć dłużej niż obiekt,
- funkcji z C, które szukają `'\0'` na końcu napisu,
- zmieniania znaków.
:::
:::

### `std::span` (C++20)

`span<T>` robi dla dowolnych elementów to, co `string_view` robi dla znaków: opisuje ciągły kawałek
pamięci, który należy do kogoś innego. Przyjmie `vector`, `array` i zwykłą tablicę. Jest jedna istotna
różnica: `span<T>` **pozwala zmieniać** elementy. Gdy funkcja ma tylko czytać, pisz `span<const T>`.

```cpp
#include <algorithm>
#include <array>
#include <cmath>
#include <iostream>
#include <span>
#include <vector>

// Największy skok między kolejnymi odczytami — tylko czyta
double max_jump(std::span<const double> r) {
    double best = 0;
    for (std::size_t i = 1; i < r.size(); ++i)
        best = std::max(best, std::abs(r[i] - r[i - 1]));
    return best;
}

// Przycina odczyty do zakresu — modyfikuje w miejscu
void clamp_all(std::span<double> r, double lo, double hi) {
    for (double& x : r) x = std::clamp(x, lo, hi);
}

int main() {
    std::vector<double>   hall{20.5, 21.0, 25.5, 22.0};
    std::array<double, 3> lab{18.0, 18.5, 30.0};
    double                raw[]{-5.0, 0.0, 99.0, 12.0};

    std::cout << max_jump(hall) << ' ' << max_jump(lab) << ' ' << max_jump(raw) << '\n';

    std::span all{raw};
    std::cout << max_jump(all.first(2)) << '\n';   // tylko {-5, 0}

    clamp_all(raw, 0.0, 40.0);
    for (double x : raw) std::cout << x << ' ';
    std::cout << '\n';
}
```

Wynik:

```text
4.5 11.5 99
5
0 0 40 12
```

Rozmiar może być też częścią typu. `span<const float, 3>` przyjmie wyłącznie trzy elementy, a błąd
wychodzi przy kompilacji. Taki `span` nie musi nawet przechowywać długości:

```cpp
#include <iostream>
#include <span>

float dot(std::span<const float, 3> a, std::span<const float, 3> b) {
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
}

int main() {
    float u[3]{1, 2, 3}, w[3]{4, 5, 6};
    std::cout << dot(u, w) << '\n';     // 32
    // float bad[2]{};
    // dot(u, bad);                     // nie skompiluje się: rozmiar 2 zamiast 3
    static_assert(sizeof(std::span<const float, 3>) == sizeof(float*));
}
```

Wynik:

```text
32
```

::: porownanie
::: plus
**Dobry do**

- jednej funkcji zamiast osobnych wersji dla `vector`, `array` i `T[]`,
- przekazywania fragmentu tablicy (`first`, `last`, `subspan`),
- zastąpienia niebezpiecznej pary „wskaźnik + rozmiar”.
:::

::: minus
**Słaby do**

- trzymania dłużej niż żyje kontener, bo realokacja `vector` go unieważnia,
- danych rozrzuconych po pamięci (`list`, `deque`, `map`),
- dodawania i usuwania elementów, bo `span` ma stały rozmiar.
:::
:::

### Jaki typ parametru wybrać?

| Funkcja ma… | Typ parametru | Dlaczego |
|---|---|---|
| tylko przeczytać tekst | `std::string_view` | przyjmie każdy napis bez kopii |
| zachować tekst na później | `std::string` (przez wartość) | i tak potrzebuje własnej kopii, a wywołujący może ją przenieść |
| przekazać tekst do funkcji z C | `const std::string&` | `c_str()` gwarantuje `'\0'` na końcu |
| przeczytać ciąg elementów | `std::span<const T>` | działa dla `vector`, `array` i tablic C |
| zmienić elementy w miejscu | `std::span<T>` | modyfikuje oryginał, bez kopii |
| dodawać lub usuwać elementy | `std::vector<T>&` | tylko kontener może zmienić swój rozmiar |

## Biblioteka Ranges [algorytmy, adaptery i operator `|`]{.sub}

### Algorytmy na zakresach i projekcje

Każdy algorytm z `<algorithm>` ma odpowiednik w przestrzeni `std::ranges`. Różnice są dwie. Po pierwsze,
podajesz cały kontener zamiast pary `begin()`/`end()`, więc nie da się już pomylić iteratorów z dwóch różnych
kontenerów. Po drugie, algorytmy przyjmują **projekcję**: funkcję albo wskaźnik na pole, który mówi,
*na co patrzeć* przy porównywaniu. Argument `{}` przed projekcją oznacza domyślny komparator (`<`).

```cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Book {
    std::string title;
    int year;
    double rating;
};

int main() {
    std::vector<Book> shelf{{"Lalka", 1890, 4.5}, {"Solaris", 1961, 4.8},
                            {"Ferdydurke", 1937, 4.1}, {"Wiedzmin", 1993, 4.6}};

    // projekcja: porównuj po tym, co zwraca &Book::year — bez pisania lambdy z dwoma argumentami
    std::ranges::sort(shelf, {}, &Book::year);
    for (const auto& b : shelf) std::cout << b.year << ' ' << b.title << '\n';

    auto best = std::ranges::max_element(shelf, {}, &Book::rating);
    std::cout << "najwyzej oceniana: " << best->title << '\n';

    auto it = std::ranges::find(shelf, "Solaris", &Book::title);   // szukamy po tytule
    std::cout << "Solaris wydano w " << it->year << '\n';

    auto modern = std::ranges::count_if(shelf, [](int y) { return y > 1950; }, &Book::year);
    std::cout << "po 1950: " << modern << '\n';

    std::ranges::sort(shelf, std::ranges::greater{}, &Book::rating);   // malejąco po ocenie
    std::cout << "ranking: " << shelf.front().title << ", " << shelf.back().title << " na koncu\n";
}
```

Wynik:

```text
1890 Lalka
1937 Ferdydurke
1961 Solaris
1993 Wiedzmin
najwyzej oceniana: Solaris
Solaris wydano w 1961
po 1950: 2
ranking: Solaris, Ferdydurke na koncu
```

Bez projekcji pierwsze sortowanie wymagałoby lambdy
`[](const Book& a, const Book& b) { return a.year < b.year; }`, a w niej łatwo pomylić `a` z `b`
albo `<` z `>`.

### Potok

Adapter z przestrzeni `std::views` bierze zakres i zwraca widok, który przy odczycie coś z elementami
robi. Adaptery łączymy operatorem `|` i czytamy od lewej do prawej, jak polecenia w terminalu.
Poniżej: z listy plików bierzemy źródła `.cpp` i odcinamy rozszerzenie. Żaden krok nie tworzy kopii,
nawet nazwy są widokami na napisy z wektora.

```cpp
#include <iostream>
#include <ranges>
#include <string>
#include <string_view>
#include <vector>

int main() {
    std::vector<std::string> files{"main.cpp", "notatki.txt", "utils.cpp", "README.md", "test.cpp"};

    auto sources = files
        | std::views::filter([](std::string_view f) { return f.ends_with(".cpp"); })
        | std::views::transform([](std::string_view f) { return f.substr(0, f.size() - 4); });

    for (std::string_view name : sources) std::cout << name << ' ';
    std::cout << '\n';
}
```

Wynik:

```text
main utils test
```

### Ściągawka adapterów

| Adapter | Co robi | Przykład |
|---|---|---|
| `views::filter(p)` | zostawia elementy, dla których `p` zwraca `true` | `{1,2,3,4}` → `{2,4}` dla parzystych |
| `views::transform(f)` | zamienia każdy `x` na `f(x)` | `{1,2,3}` → `{1,4,9}` dla `x*x` |
| `views::take(n)` | pierwsze `n` elementów | `{5,6,7,8}` → `{5,6}` |
| `views::drop(n)` | wszystko poza pierwszymi `n` | `{5,6,7,8}` → `{7,8}` |
| `views::take_while(p)` | elementy aż do pierwszego, który nie spełnia `p` | `{1,2,9,3}` → `{1,2}` dla `x<5` |
| `views::drop_while(p)` | elementy od pierwszego, który nie spełnia `p` | `{1,2,9,3}` → `{9,3}` dla `x<5` |
| `views::reverse` | od końca | `{1,2,3}` → `{3,2,1}` |
| `views::keys` / `values` | pierwsze / drugie pola par, np. z `map` | `{{a,1},{b,2}}` → `{a,b}` |
| `views::split(sep)` | dzieli zakres na kawałki | `"a;b;c"` → `"a"`, `"b"`, `"c"` |
| `views::join` | spłaszcza zakres zakresów | `{{1,2},{3}}` → `{1,2,3}` |
| `views::iota(a, b)` | liczby od `a` do `b - 1`; bez `b` w nieskończoność | `iota(3, 6)` → `{3,4,5}` |

### Leniwość

Zbudowanie potoku **nic nie liczy**, powstaje tylko przepis. Praca zaczyna się, gdy pętla prosi
o następny element, i trwa tylko tak długo, jak trzeba. Dlatego potok może zaczynać się od
nieskończonego ciągu `views::iota(1)`:

```cpp
#include <iostream>
#include <ranges>

int main() {
    auto r = std::views::iota(1)                         // 1, 2, 3, ... bez końca
           | std::views::filter([](int x) {
                 std::cout << "  sprawdzam " << x << '\n';
                 return x % 3 == 0;
             })
           | std::views::transform([](int x) { return x * 10; })
           | std::views::take(2);

    std::cout << "potok gotowy, nic jeszcze nie policzono\n";
    for (int x : r) std::cout << "-> " << x << '\n';
}
```

Wynik:

```text
potok gotowy, nic jeszcze nie policzono
  sprawdzam 1
  sprawdzam 2
  sprawdzam 3
-> 30
  sprawdzam 4
  sprawdzam 5
  sprawdzam 6
-> 60
  sprawdzam 7
  sprawdzam 8
  sprawdzam 9
```

![Ten sam potok krok po kroku: które elementy przechodzą przez który adapter](diagramy/leniwosc.svg)

Na końcu, po wypisaniu `60`, filtr sprawdza jeszcze 7, 8 i 9. Pętla przesuwa iterator
dalej, zanim `take` stwierdzi, że ma komplet, więc filtr szuka „na zapas” następnego pasującego
elementu. `transform` dla 9 już się nie wykona, bo nikt nie odczytał wartości. Przy tanim predykacie
to nie problem, przy kosztownym albo mającym skutki uboczne już tak.

### Zapisanie wyniku: `std::ranges::to` (C++23)

Widok nie przechowuje wyników, tylko przy każdym przejściu liczy je od nowa. Gdy wynik ma zostać na dłużej,
zamień go w kontener. `ranges::to` sam dobierze typ elementów; wystarczy podać rodzaj kontenera:

```cpp
// -std=c++23
#include <iostream>
#include <ranges>
#include <set>
#include <string>
#include <vector>

int main() {
    std::vector<std::string> tags{"cpp", "ranges", "cpp", "span", "ranges"};

    auto unique_tags = tags | std::ranges::to<std::set>();          // std::set<std::string>
    auto lengths = tags | std::views::transform(&std::string::size)
                        | std::ranges::to<std::vector>();           // std::vector<std::size_t>

    for (const auto& t : unique_tags) std::cout << t << ' ';
    std::cout << '\n';
    for (auto n : lengths) std::cout << n << ' ';
    std::cout << '\n';
}
```

Wynik:

```text
cpp ranges span
3 6 3 4 6
```

W C++20 trzeba zrobić to ręcznie, np. pętlą z `push_back` albo konstruktorem
`std::vector(r.begin(), r.end())` (dla niektórych widoków potrzebne jest wcześniej `| std::views::common`).

### Nowe adaptery w C++23

| Adapter | Co robi |
|---|---|
| `views::enumerate` | pary (indeks, element), bez osobnego licznika w pętli |
| `views::zip(a, b, …)` | idzie po kilku zakresach naraz, element po elemencie |
| `views::pairwise_transform(f)` | `f` wywołane dla każdej pary sąsiadów |
| `views::chunk(n)` | kawałki po `n` elementów |
| `views::slide(n)` | przesuwane okno szerokości `n` |
| `views::stride(n)` | co `n`-ty element |
| `views::join_with(sep)` | jak `join`, ale z separatorem między kawałkami |
| `views::cartesian_product(a, b)` | wszystkie pary z dwóch zakresów |

```cpp
// -std=c++23
#include <iostream>
#include <ranges>
#include <string>
#include <vector>

int main() {
    std::vector<std::string> players{"Ala", "Bartek", "Celina"};
    std::vector<int>         points{12, 7, 15};
    std::vector<double>      temps{2.0, 3.5, 3.0, 6.5};

    for (auto [i, name] : std::views::enumerate(players))
        std::cout << i + 1 << ". " << name << '\n';

    for (auto [name, p] : std::views::zip(players, points))
        std::cout << name << ": " << p << " pkt\n";

    // różnice między kolejnymi pomiarami
    for (double d : temps | std::views::pairwise_transform([](double a, double b) { return b - a; }))
        std::cout << d << ' ';
    std::cout << '\n';

    for (auto row : std::views::iota(1, 8) | std::views::chunk(3)) {
        for (int x : row) std::cout << x;
        std::cout << ' ';
    }
    std::cout << '\n';
}
```

Wynik:

```text
1. Ala
2. Bartek
3. Celina
Ala: 12 pkt
Bartek: 7 pkt
Celina: 15 pkt
1.5 -0.5 3.5
123 456 7
```

## Widoki w praktyce

### Konfiguracja z jednego napisu

`views::split` daje podzakresy, które w C++20 zamieniamy na `string_view` konstruktorem z dwóch
iteratorów. Klucze w mapie też są widokami: wskazują na znaki w `config`, więc mapa jest ważna tak
długo, jak żyje ten napis.

```cpp
#include <charconv>
#include <iostream>
#include <map>
#include <ranges>
#include <string_view>

int main() {
    std::string_view config = "width=800;height=600;fps=60";
    std::map<std::string_view, int> settings;

    for (auto part : config | std::views::split(';')) {
        std::string_view kv(part.begin(), part.end());     // podzakres -> string_view
        auto eq = kv.find('=');
        int value = 0;
        std::from_chars(kv.data() + eq + 1, kv.data() + kv.size(), value);
        settings[kv.substr(0, eq)] = value;
    }

    for (auto [key, value] : settings) std::cout << key << " -> " << value << '\n';
}
```

Wynik:

```text
fps -> 60
height -> 600
width -> 800
```

### Raport bez tymczasowych wektorów

Ten sam widok `unpaid` służy dwa razy: do zsumowania kwot i do wypisania listy. Zamiast lambdy wybierającej
pole można podać wskaźnik na pole (`&Order::amount`), bo adaptery wywołują go przez `std::invoke`.

```cpp
#include <iostream>
#include <ranges>
#include <string>
#include <vector>

struct Order {
    std::string customer;
    double amount;
    bool paid;
};

int main() {
    std::vector<Order> orders{
        {"Nowak", 120.0, true}, {"Kowal", 80.5, false}, {"Lis", 42.0, false},
        {"Nowak", 15.0, false}, {"Wrona", 300.0, true}};

    auto unpaid = orders | std::views::filter([](const Order& o) { return !o.paid; });

    double debt = 0;
    for (double a : unpaid | std::views::transform(&Order::amount)) debt += a;

    std::cout << "Do zaplaty:\n";
    for (const auto& o : unpaid) std::cout << "  " << o.customer << ' ' << o.amount << '\n';
    std::cout << "Razem: " << debt << '\n';
}
```

Wynik:

```text
Do zaplaty:
  Kowal 80.5
  Lis 42
  Nowak 15
Razem: 137.5
```

### Wyszukiwanie w `unordered_map` bez tworzenia napisu

Zwykłe `find` w mapie z kluczem `std::string` wymaga `std::string`, więc zapytanie z `string_view`
albo literałem tworzy kopię. Od C++20 można tego uniknąć: wystarczy funkcja haszująca i porównanie,
które oznaczą się jako „przezroczyste” (`is_transparent`). Dla `std::map` wystarczy samo `std::less<>`.

```cpp
#include <iostream>
#include <string>
#include <string_view>
#include <unordered_map>

// Haszowanie, które przyjmuje string, string_view i const char* bez konwersji
struct text_hash {
    using is_transparent = void;
    std::size_t operator()(std::string_view s) const { return std::hash<std::string_view>{}(s); }
};

int main() {
    std::unordered_map<std::string, int, text_hash, std::equal_to<>> stock{{"jablka", 40}, {"gruszki", 12}};

    std::string_view wanted = "gruszki";
    if (auto it = stock.find(wanted); it != stock.end())     // zero tymczasowych std::string
        std::cout << it->first << ": " << it->second << '\n';
}
```

Wynik:

```text
gruszki: 12
```

## Pułapki

### Czas życia

**1. Wiszący widok (*dangling view*).** Widok na obiekt tymczasowy przestaje być ważny razem z końcem
wyrażenia. Kompiluje się bez ostrzeżeń, działa „czasem”:

```cpp
std::string full_name() { return "Anna Nowak"; }

std::string_view name = full_name();   // tymczasowy std::string znika po średniku
std::cout << name;                     // niezdefiniowane zachowanie

std::string keep = full_name();
std::string_view ok = keep;            // OK, dopóki żyje `keep`
```

**2. Widok w polu klasy.** Obiekt żyje dłużej niż napis, z którego go zbudowano:

```cpp
struct Config {
    std::string_view path;             // tylko adres cudzego tekstu
};

Config load() {
    std::string p = "/etc/app.conf";
    return Config{p};                  // `p` ginie przy wyjściu z funkcji — path wisi
}
```

Pole, które ma przechowywać tekst, powinno być `std::string`.

**3. Realokacja pod widokiem.** `push_back`, `insert` czy `reserve` mogą przenieść elementy `vector`
pod nowy adres. Wszystkie `span`-y, iteratory i wskaźniki na stare miejsce przestają być ważne:

```cpp
std::vector<int> data{1, 2, 3};
std::span<int> first_two = std::span{data}.first(2);
data.push_back(4);                     // możliwa realokacja
first_two[0] = 10;                     // niezdefiniowane zachowanie
```

To samo dotyczy `std::string` i zrobionych z niego `string_view`.

**4. `string_view` nie kończy się zerem.** Funkcje z C czytają aż do `'\0'`, więc dostaną więcej, niż
widzi widok:

```cpp
#include <cstdlib>
#include <iostream>
#include <string_view>

int main() {
    std::string_view number = "123456";
    std::string_view first3 = number.substr(0, 3);   // "123"
    std::cout << std::atoi(first3.data()) << '\n';    // 123456 — atoi czyta do '\0'!
}
```

Wynik:

```text
123456
```

Gdy potrzebujesz napisu w stylu C, zrób kopię: `std::string(first3).c_str()`.

**5. Widok zwrócony z funkcji na jej zmienną lokalną.**

```cpp
auto evens() {
    std::vector<int> v{1, 2, 3, 4};
    return v | std::views::filter([](int x) { return x % 2 == 0; });   // widok na `v`, które zaraz zginie
}
```

Zwróć kontener (`| std::ranges::to<std::vector>()`) albo przyjmij źródło jako parametr.

**6. Obiekt tymczasowy: potok tak, `span` i `string_view` nie.** Adaptery z `<ranges>` rozpoznają
tymczasowy kontener i przenoszą go do wnętrza widoku (`std::ranges::owning_view`). Proste widoki
tego nie potrafią, zawsze tylko wskazują:

```cpp
std::vector<int> make() { return {1, 2, 3}; }
std::string name()      { return "Anna"; }

auto r = make() | std::views::take(2);   // OK: wektor przeniesiony do środka widoku
std::span<const int> s = make();         // wiszący — wektor znika po średniku
std::string_view sv = name();            // wiszący
```

Przeniesienie do `owning_view` weszło jako poprawka do C++20 (P2415), więc starsze kompilatory mogą
taki potok odrzucić.

### Kontenery

**7. `map::operator[]` dopisuje brakujący klucz.** To wygodne przy zliczaniu (`count[word]++`), ale
zdradliwe przy sprawdzaniu. Z tego samego powodu `operator[]` nie działa dla `const std::map`. Tam
zostaje `at()` (rzuca wyjątek, gdy klucza brak), `find` albo `contains`:

```cpp
#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<std::string, int> votes{{"tak", 12}, {"nie", 5}};

    if (votes["wstrzymal"] > 0) std::cout << "ktos sie wstrzymal\n";    // tylko „sprawdzamy”…
    std::cout << "rozmiar: " << votes.size() << '\n';                   // …a doszedł trzeci klucz

    std::cout << std::boolalpha << votes.contains("brak") << '\n';      // C++20, nic nie dopisuje
    std::cout << "rozmiar: " << votes.size() << '\n';
}
```

Wynik:

```text
rozmiar: 3
false
rozmiar: 3
```

**8. `erase` w pętli unieważnia iterator.** Klasyczny błąd:

```cpp
for (auto it = v.begin(); it != v.end(); ++it)
    if (*it < 40) v.erase(it);           // `it` jest już nieważny, a ++it to UB
```

Poprawna pętla musi używać wartości zwracanej przez `erase` (`it = v.erase(it)` i bez `++it` w tej
gałęzi). Od C++20 prościej użyć `std::erase_if`. Działa dla kontenerów sekwencyjnych (poza `array`)
i asocjacyjnych, a zwraca liczbę usuniętych elementów:

```cpp
#include <iostream>
#include <map>
#include <string>
#include <vector>

int main() {
    std::vector<int> scores{55, 12, 78, 30, 91, 8};
    auto removed = std::erase_if(scores, [](int s) { return s < 40; });   // C++20
    std::cout << "usunieto " << removed << ", zostalo:";
    for (int s : scores) std::cout << ' ' << s;
    std::cout << '\n';

    std::map<std::string, int> stock{{"cukier", 0}, {"mleko", 4}, {"sol", 0}};
    std::erase_if(stock, [](const auto& kv) { return kv.second == 0; });  // działa też dla map
    for (const auto& [name, n] : stock) std::cout << name << ": " << n << '\n';
}
```

Wynik:

```text
usunieto 3, zostalo: 55 78 91
mleko: 4
```

### Adaptery z `<ranges>`

**9. `filter` nie przejdzie przez `const&`.** `filter_view` zapamiętuje pierwszy pasujący element przy
pierwszym `begin()`, żeby kolejne wywołania były szybkie. Zapamiętywanie zmienia obiekt, więc `begin()`
nie jest `const`:

```cpp
void show(const auto& r) { for (auto x : r) std::cout << x; }   // nie skompiluje się dla filter
void show(auto&& r)      { for (auto x : r) std::cout << x; }   // działa
```

Widoki przekazuj przez wartość albo przez `auto&&`.

**10. Zmiana elementów tak, że przestają pasować do filtra.** Przez widok z `filter` można modyfikować
elementy, ale jeśli po zmianie przestaną spełniać warunek, kolejne przejście po tym samym widoku jest
niezdefiniowanym zachowaniem, bo zapamiętany początek może wskazywać na element, który już nie pasuje.

**11. `transform` przed `filter` liczy podwójnie.** Filtr musi zobaczyć wynik `transform`, żeby
zdecydować, a pętla odczytuje go jeszcze raz:

```cpp
#include <iostream>
#include <ranges>
#include <vector>

int main() {
    int calls = 0;
    std::vector<int> v{3, 8, 1, 9, 4};
    auto big = v | std::views::transform([&](int x) { ++calls; return x * 100; })
                 | std::views::filter([](int x) { return x > 350; });

    for (int x : big) std::cout << x << ' ';
    std::cout << "\nwywolania transform: " << calls << '\n';
}
```

Wynik:

```text
800 900 400
wywolania transform: 8
```

Pięć elementów, osiem wywołań: pięć na potrzeby filtra i trzy przy odczycie. Gdy funkcja jest droga,
zamień kolejność kroków albo zapisz wyniki do kontenera.

**12. `split` zwraca podzakresy, nie napisy.** Element z `views::split` to para iteratorów, a nie
`std::string`. Żeby go wypisać czy porównać, zamień go na `std::string_view(part.begin(), part.end())`.

## Ciekawostki

### `std::ranges::dangling`

Algorytmy z `std::ranges` sprawdzają, czy dostały obiekt tymczasowy. Jeśli tak, zamiast iteratora
zwracają pusty typ `std::ranges::dangling`. Próba wyłuskania kończy się błędem kompilacji, a nie cichym
błędem w działaniu. Wyjątkiem są zakresy „pożyczone” (*borrowed*), np. `string_view` i `span`: ich
iteratory wskazują na cudze dane, więc mogą przeżyć sam widok.

```cpp
#include <algorithm>
#include <iostream>
#include <string>
#include <string_view>
#include <type_traits>

std::string make_label() { return "etykieta"; }

int main() {
    auto a = std::ranges::find(make_label(), 'k');                     // tymczasowy std::string
    static_assert(std::is_same_v<decltype(a), std::ranges::dangling>); // *a się nie skompiluje

    std::string label = make_label();
    auto b = std::ranges::find(std::string_view{label}, 'k');         // string_view jest „pożyczony”
    std::cout << *b << '\n';                                           // k
}
```

Wynik:

```text
k
```

### Adaptery da się składać i nazywać

Adapter bez danych (`views::filter(p)`) to zwykły obiekt. Można go zapisać w zmiennej, połączyć z innymi
przez `|` i dostać nowy adapter, którego da się użyć dla różnych źródeł:

```cpp
#include <iostream>
#include <ranges>
#include <vector>

int main() {
    // adaptery bez danych można składać i nazwać jak zwykłe zmienne
    auto odd      = std::views::filter([](int x) { return x % 2 != 0; });
    auto doubled  = std::views::transform([](int x) { return 2 * x; });
    auto first_3  = std::views::take(3);
    auto pipeline = odd | doubled | first_3;     // nowy adapter, wciąż bez danych

    std::vector<int> a{1, 2, 3, 4, 5, 6, 7};
    std::vector<int> b{9, 9, 10, 11};
    for (int x : a | pipeline) std::cout << x << ' ';   // 2 6 10
    std::cout << '\n';
    for (int x : b | pipeline) std::cout << x << ' ';   // 18 18 22
    std::cout << '\n';
}
```

Wynik:

```text
2 6 10
18 18 22
```

### Ile zajmują widoki

```cpp
#include <iostream>
#include <ranges>
#include <span>
#include <string>
#include <string_view>
#include <vector>

int main() {
    std::vector<int> v;
    auto f = v | std::views::filter([](int) { return true; });
    std::cout << "string      " << sizeof(std::string) << '\n'
              << "string_view " << sizeof(std::string_view) << '\n'
              << "span<int>   " << sizeof(std::span<int>) << '\n'
              << "span<int,4> " << sizeof(std::span<int, 4>) << '\n'
              << "filter_view " << sizeof(f) << '\n';
}
```

Wynik:

```text
string      32
string_view 16
span<int>   16
span<int,4> 8
filter_view 16
```

Wyniki z GCC na 64-bitowym systemie. `span` z rozmiarem w typie nie musi pamiętać długości, więc
zajmuje tyle co jeden wskaźnik.

### Generator jako źródło widoku (C++23)

Korutyna zwracająca `std::generator<T>` jest zakresem, więc można ją wpiąć na początek potoku. Generator
też jest leniwy: liczy kolejny wyraz dopiero wtedy, gdy ktoś o niego poprosi.

```cpp
// -std=c++23
#include <generator>
#include <iostream>
#include <ranges>

// Ciąg Collatza: n -> n/2 albo 3n+1, aż do 1
std::generator<int> collatz(int n) {
    while (true) {
        co_yield n;
        if (n == 1) co_return;
        n = (n % 2 == 0) ? n / 2 : 3 * n + 1;
    }
}

int main() {
    for (int x : collatz(6)) std::cout << x << ' ';
    std::cout << '\n';
    for (int x : collatz(27) | std::views::drop(100) | std::views::take(5)) std::cout << x << ' ';
    std::cout << '\n';
}
```

Wynik:

```text
6 3 10 5 16 8 4 2 1
53 160 80 40 20
```

### Nowsze API kontenerów (C++17 i C++20)

Te metody skracają typowy kod i usuwają zbędne kopie:

| Metoda | Co robi |
|---|---|
| `emplace_back(args…)` | buduje element na miejscu; od C++17 zwraca do niego referencję |
| `try_emplace(k, args…)` | wstawia tylko wtedy, gdy klucza nie ma; inaczej nie tworzy nawet wartości |
| `insert_or_assign(k, v)` | wstawia albo nadpisuje, i mówi, co zrobił |
| `contains(k)` (C++20) | czy klucz istnieje, bez dopisywania |
| `std::erase_if(c, p)` (C++20) | usuwa elementy spełniające warunek (kontenery sekwencyjne i asocjacyjne) |

```cpp
#include <iostream>
#include <map>
#include <string>
#include <vector>

struct Point {
    int x, y;
};

int main() {
    std::vector<Point> path;
    Point& p = path.emplace_back(3, 4);   // C++17: zwraca referencję; C++20: działa też dla agregatów
    p.y = 5;

    std::map<std::string, std::string> users;
    users.try_emplace("ala", "Ala Nowak");          // wstawia, bo klucza nie ma
    users.try_emplace("ala", "Ktos Inny");          // nic nie robi — klucz już jest
    users.insert_or_assign("bob", "Bob Lis");       // wstawia albo nadpisuje
    users.insert_or_assign("bob", "Bob Lisowski");

    for (const auto& [login, name] : users)         // C++17: structured bindings
        std::cout << login << " -> " << name << '\n';

    if (auto it = users.find("ala"); it != users.end())   // C++17: if z inicjalizacją
        std::cout << "znaleziono: " << it->second << '\n';

    std::cout << path[0].x << ',' << path[0].y << '\n';
}
```

Wynik:

```text
ala -> Ala Nowak
bob -> Bob Lisowski
znaleziono: Ala Nowak
3,5
```

### Small String Optimization (SSO)

Krótki `std::string` nie alokuje pamięci. Znaki mieszczą się w samym obiekcie, w miejscu, gdzie
normalnie leżałby wskaźnik i pojemność. Limit zależy od biblioteki: 15 znaków w libstdc++ (GCC)
i w MSVC, 22 w libc++ (Clang na macOS). Wynik poniżej pochodzi z GCC.

```cpp
#include <iostream>
#include <string>

bool inside(const std::string& s) {      // czy znaki leżą w samym obiekcie?
    auto obj = reinterpret_cast<const char*>(&s);
    return s.data() >= obj && s.data() < obj + sizeof s;
}

int main() {
    std::string small = "agh";
    std::string big(40, 'x');
    std::cout << std::boolalpha
              << "pojemnosc pustego: " << std::string{}.capacity() << '\n'
              << "\"agh\" w obiekcie: " << inside(small) << '\n'
              << "40 znakow w obiekcie: " << inside(big) << '\n';
}
```

Wynik:

```text
pojemnosc pustego: 15
"agh" w obiekcie: true
40 znakow w obiekcie: false
```

Konsekwencja dla widoków: przeniesienie (`std::move`) długiego napisu oddaje nowemu obiektowi ten sam
bufor na stercie, ale krótki napis jest kopiowany znak po znaku. `string_view` zrobiony przed
przeniesieniem wskazuje wtedy na stary obiekt i nie wolno na nim polegać w żadnym z tych przypadków.

### Przenoszenie węzłów między mapami (C++17)

Kontenery węzłowe (`map`, `set`, `unordered_map`…) pozwalają wyjąć węzeł razem z elementem (`extract`)
i wpiąć go w inny kontener tego samego typu. Element nie jest kopiowany ani przenoszony,
nie ma też nowej alokacji. Póki węzeł jest wyjęty, można nawet zmienić jego klucz. `merge` przenosi
naraz wszystkie węzły, których klucze nie kolidują z już obecnymi:

```cpp
#include <iostream>
#include <map>
#include <string>

int main() {
    std::map<int, std::string> todo{{1, "kupic mleko"}, {2, "oddac projekt"}, {3, "silownia"}};
    std::map<int, std::string> done;

    auto node = todo.extract(2);           // wyjmujemy węzeł — bez kopii i bez nowej alokacji
    node.key() = 100;                      // klucz można zmienić, póki węzeł jest „luzem”
    done.insert(std::move(node));

    std::map<int, std::string> extra{{4, "pranie"}, {1, "duplikat"}};
    todo.merge(extra);                     // przenosi węzły, których klucze nie kolidują

    for (const auto& [k, v] : todo) std::cout << "todo " << k << ": " << v << '\n';
    for (const auto& [k, v] : done) std::cout << "done " << k << ": " << v << '\n';
    std::cout << "w extra zostalo: " << extra.size() << " (" << extra.begin()->second << ")\n";
}
```

Wynik:

```text
todo 1: kupic mleko
todo 3: silownia
todo 4: pranie
done 100: oddac projekt
w extra zostalo: 1 (duplikat)
```

### Kontenery na pamięci z bufora (PMR, C++17)

Kontenery z przestrzeni `std::pmr` biorą pamięć z obiektu `memory_resource` zamiast z globalnego
`new`. `monotonic_buffer_resource` tylko przesuwa wskaźnik w podanym buforze, więc alokacja to kilka
instrukcji, a zwolnienie odbywa się raz, przy niszczeniu areny. Przydaje się w pętlach gry, parserach
i wszędzie tam, gdzie powstaje dużo krótko żyjących obiektów.

```cpp
#include <array>
#include <cstddef>
#include <iostream>
#include <memory_resource>
#include <vector>

int main() {
    std::array<std::byte, 1024> buffer;                              // pamięć na stosie
    std::pmr::monotonic_buffer_resource arena(buffer.data(), buffer.size(),
                                              std::pmr::null_memory_resource());

    std::pmr::vector<int> ids(&arena);      // ten vector bierze pamięć z `buffer`, nie z new
    for (int i = 0; i < 50; ++i) ids.push_back(i * i);

    std::cout << "elementow: " << ids.size() << ", ostatni: " << ids.back() << '\n';
}   // arena zwalnia wszystko naraz — bez pojedynczych delete
```

Wynik:

```text
elementow: 50, ostatni: 2401
```

Bufor ma 1 KB, a `null_memory_resource()` sprawia, że po jego wyczerpaniu dostaniemy wyjątek zamiast
cichego powrotu do sterty.

### Co jeszcze nadchodzi

- **`std::mdspan`** (C++23): wielowymiarowy widok na ciągłą pamięć, z indeksowaniem `m[wiersz, kolumna]`.
- **`std::inplace_vector<T, N>`** (C++26): `vector` o maksymalnej pojemności ustalonej w typie, bez alokacji.
- **`std::hive`** (C++26): kontener, w którym wstawianie i usuwanie nie unieważnia wskaźników do pozostałych elementów.

## Podsumowanie

- **Widok nie posiada danych.** Kopiuje się tanio, ale źródło musi żyć dłużej niż on.
- `string_view` i `span` to najlepsze typy parametrów dla funkcji, które czytają (albo zmieniają w miejscu) ciągłe dane.
- Adaptery z `std::views` łączysz operatorem `|`; potok jest leniwy i liczy tylko to, o co poprosi pętla.
- Gdy wynik ma przetrwać, zamień widok w kontener (`std::ranges::to` w C++23).
- Większość pułapek to ta sama sytuacja: **dane zniknęły, a widok dalej na nie wskazuje**.

## Źródła

- cppreference: [`std::string_view`](https://en.cppreference.com/w/cpp/string/basic_string_view),
  [`std::span`](https://en.cppreference.com/w/cpp/container/span),
  [biblioteka Ranges](https://en.cppreference.com/w/cpp/ranges)
- Nicolai M. Josuttis, *C++20 — The Complete Guide*: rozdziały o `span`, zakresach i widokach
- [hackingcpp.com](https://hackingcpp.com/cpp/std/containers.html): ściągawki i infografiki o kontenerach i algorytmach
- Bjarne Stroustrup, *A Tour of C++* (wyd. 3): rozdziały o kontenerach, algorytmach i zakresach
- [Compiler Explorer](https://godbolt.org): do sprawdzania przykładów na różnych kompilatorach

---
title: Inteligentne wskaźniki
subtitle: "unique_ptr, shared_ptr, weak_ptr: kto sprząta pamięć"
lang: pl
---

# Podstawy {#podstawy}

## Po co to wszystko [problem z new i delete]{.sub}

Każde `new` wymaga dokładnie jednego `delete`. Wyjątek, wczesny `return` albo zapomnienie i pamięć wycieka. **Inteligentny wskaźnik** to obiekt, który sam woła `delete` w destruktorze, czyli stosuje RAII do pamięci.

::: skip
**Znasz już RAII?** Od razu do konkretnych typów. [Przejdź dalej ↓](#typy)
:::

# Typy wskaźników {#typy}

## unique_ptr [jeden właściciel]{.sub}

`std::unique_ptr` nie da się skopiować, można go tylko przenieść. Po `std::move` stary wskaźnik jest pusty, a obiekt zostaje zniszczony, gdy kończy się życie ostatniego właściciela.

```cpp
#include <iostream>
#include <memory>

struct Plik {
    Plik()  { std::cout << "otwieram\n"; }
    ~Plik() { std::cout << "zamykam\n"; }
};

int main() {
    auto p = std::make_unique<Plik>();
    auto q = std::move(p);
    std::cout << "p puste: " << (p == nullptr) << '\n';
    std::cout << "koniec main\n";
}
```

Wynik:

```text
otwieram
p puste: 1
koniec main
zamykam
```

## shared_ptr i weak_ptr [współdzielenie]{.sub}

`std::shared_ptr` liczy właścicieli w osobnym **bloku kontrolnym**. Obiekt ginie, gdy licznik spada do zera. `std::weak_ptr` patrzy na obiekt, ale nie zwiększa licznika.

![Dwa shared_ptr na stosie wskazują ten sam blok kontrolny, który wskazuje obiekt na stercie](diagramy/shared.svg)

```cpp
#include <iostream>
#include <memory>

int main() {
    auto a = std::make_shared<int>(42);
    std::cout << "licznik: " << a.use_count() << '\n';
    {
        auto b = a;
        std::cout << "licznik: " << a.use_count() << '\n';
    }
    std::weak_ptr<int> w = a;
    std::cout << "licznik: " << a.use_count() << '\n';
    a.reset();
    std::cout << "wygasł: " << w.expired() << '\n';
}
```

Wynik:

```text
licznik: 1
licznik: 2
licznik: 1
wygasł: 1
```

<details><summary>Dlaczego weak_ptr?</summary>

Dwa obiekty trzymające się nawzajem przez `shared_ptr` nigdy nie zejdą do licznika zero. Jedna strona cyklu powinna być `weak_ptr`.

</details>

# Wybór {#wybor}

## Porównanie [który kiedy]{.sub}

::: porownanie
::: plus
**unique_ptr dobry do**

- jednego, jasnego właściciela
- pól klasy i fabryk
:::

::: minus
**shared_ptr słaby do**

- kodu, gdzie liczy się wydajność (licznik atomowy)
- cykli bez `weak_ptr`
:::
:::

::: sortable
| Typ | Kopiowanie | Koszt dostępu | Polecany |
|---|---|---|---|
| `unique_ptr` | — | O(1) | ★★★ |
| `shared_ptr` | O(1) | O(1) | ★★ |
| `weak_ptr` | O(1) | O(1) | ★ |
:::

# Dodatek {#dodatek}

## Schemat z promptu [test PROMPT-DIAGRAM.md]{.sub}

![std::vector: trzy wskaźniki nad blokiem 8 komórek i realokacja przy push_back](diagramy/vector.svg)

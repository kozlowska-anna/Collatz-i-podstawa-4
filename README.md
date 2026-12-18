# Collatz i podstawa 4

**Czy zapis dziesiętny potrafi ukryć prostą regułę?** W tym eksperymencie szukamy zapisu, w którym przejście od jednej liczby nieparzystej do następnej działa jak klawisz Backspace. Każde takie przejście usuwa dokładnie jedną cyfrę. Potem pytamy, ile to kosztuje i którą podstawę warto wybrać.

Punkt wyjścia to pytanie Ani o matematykę i AI. Materiał powstał w rozmowie z ChatGPT 18 grudnia 2026 r. Zawiera również wcześniejsze próby, przykłady do liczenia na kartce, pełny dowód i kod do sprawdzania wyników.

> **Zakres wyniku.** Podstawa 4 wygrywa wśród całkowitych podstaw od 2 wzwyż przy konkretnej mierze kosztu jednego bloku. Kodujemy każdą liczbę naturalną, ale starty będące kodami stanowią tylko część dodatnich liczb całkowitych. Hipoteza Collatza pozostaje poza zasięgiem tego dowodu. Nie ustaliliśmy pierwszeństwa wyniku.

## Zacznij od 47

W systemie czwórkowym $47=233_4$. Przez **blok** rozumiemy jedno $3x+1$ i wszystkie następujące bezpośrednio po nim dzielenia przez dwa, aż wynik będzie znów nieparzysty. Dla każdej liczby w pierwszej kolumnie budujemy osobną liczbę startową w trzeciej.

| Liczba | Cyfry w podstawie 4 | Kod poddawany operacji Collatza | Dzieleń do kolejnego kodu |
|---:|---:|---:|---:|
| 47 | `233` | 158 451 029 | 12 |
| 11 | `23` | 116 053 | 12 |
| 2 | `2` | 85 | 8 |
| 0 | `0` | 1 | koniec |

Pierwszy wiersz można sprawdzić wprost. Zachodzi $3\cdot158451029+1=4096\cdot116053$. Ponieważ $4096=2^{12}$, po dwunastu dzieleniach zostaje 116 053, kod liczby 11. Na końcu zera w lewej kolumnie nie przetwarzamy ponownie.

**Najważniejsze rozróżnienie.** Zapis `233` w podstawie 4 i zapis `47` w podstawie 10 oznaczają tę samą liczbę. Wartość 158 451 029 jest inną liczbą, którą przypisuje jej funkcja kodująca. Właśnie na tym przypisaniu polega sztuczka.

## Ścieżki lektury

| Chcę zrozumieć… | Gdzie zajrzeć |
|---|---|
| Jakie pytania i decyzje doprowadziły do kodu | [01 · Od dziesięciu palców do kasowania cyfr](docs/01-decyzje.md) |
| Jak zaplanować przyszłe parzystości liczby, także dla „ANIA” | [02 · Pierwszy eksperyment](docs/02-parzystosc.md) |
| Jak własnoręcznie zakodować i odczytać 47 | [03 · Konstrukcja krok po kroku](docs/03-konstrukcja.md) |
| Dlaczego cztery wygrywa, nawet przy dowolnym przypisaniu cyfr | [04 · Twierdzenie i oba dowody](docs/04-dowod.md) |
| Jak z dwóch liter „AI” wyszło dokładnie 47 kroków | [05 · Akta liczby 47](docs/05-liczba-47.md) |
| Co sprawdzono, jak powtórzyć próby i gdzie można pójść dalej | [06 · Warsztat, ćwiczenia i źródła](docs/06-warsztat.md) |

Na pierwsze spotkanie z konstrukcją wystarczą rozdziały 01, 03 i 05. Rozdział 02 jest niezależny. Do formalnego dowodu wystarczy 03. Do wydruku jest [pierwotna, pięciostronicowa wersja PDF](Collatz_i_podstawa_4.pdf).

## Własne doświadczenia

**W przeglądarce.** Pobierz [laboratorium.html](laboratorium.html) przez przycisk pobierania pliku na GitHubie i otwórz lokalnie. To pojedynczy plik. Można zmieniać liczbę i podstawę, porównać wariant malejący, zakodować tekst i przejść po blokach. Obliczenia wykonuje przeglądarka, bez serwera i zewnętrznych bibliotek.

**W Pythonie 3.9 lub nowszym.** W katalogu repozytorium wykonaj poniższe polecenia. Na Windows można zastąpić `python3` przez `py -3`.

```sh
python3 -B collatz_kod.py
python3 -B eksperymenty.py
python3 -B -m unittest discover -s testy -v
```

Pierwszy program to [pierwotna implementacja](collatz_kod.py) wraz z testami. [Drugi](eksperymenty.py) odtwarza doświadczenia i generuje [tabele CSV](dane). Testy porównują zapisane dane z obliczeniami. Programy nie potrzebują instalacji pakietów, sieci, uprawnień administratora ani kluczy API. Kodowanie jest odwracalne. Do prób używaj tekstów, które możesz ujawnić.

## Co dokładnie wygrywa

Liczymy zwykłe kroki w najdroższym pojedynczym bloku i dzielimy przez pojemność cyfry w bitach. Operacja $3x+1$ kosztuje jeden krok, każde dzielenie przez 2 kolejny. Dla podstawy 4 maksymalny koszt wynosi 13 kroków na cyfrę, czyli **6,5 kroku na bit**. Przy dodatkowym wymogu spadku wartości po każdym bloku wynosi 14 kroków na cyfrę, czyli 7 na bit.

To kryterium wybraliśmy na potrzeby zadania. Na przykład dla samej liczby 47 kod w podstawie 15 dochodzi do 1 po 19 krokach, a czwórkowy po 35. [Porównaj wszystkie podstawy od 2 do 60](dane/podstawy.csv).

A skąd wzięło się 47 w historii o AI? Zacznij od liczby **13 005 589**. Wykonuj zwykłe kroki Collatza, licząc od zera do pierwszej jedynki. [Tu można sprawdzić każdy z nich](dane/kroki.csv).

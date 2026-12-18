[Spis treści](../README.md) · [Wstecz · Akta liczby 47](05-liczba-47.md)

# 06. Warsztat do samodzielnego badania

Można przejść całą konstrukcję bez uruchamiania programu. Jeśli masz kwadrans, rozpisz 47 z rozdziału 03, a następnie wykonaj zadanie 1. Przy drugiej lekturze spróbuj obalić limit z rozdziału 04. Wypisz wszystkie możliwości przy 11 dzieleniach i sprawdź, w którym miejscu zabraknie czwartej cyfry.

## Laboratorium bez instalacji

Pobierz [laboratorium.html](../laboratorium.html) jako plik i otwórz go w przeglądarce obsługującej BigInt oraz TextEncoder i TextDecoder. Podgląd źródła na GitHubie pokazuje kod HTML. Obliczenia wykonuje dopiero otwarta lokalnie strona.

- W trybie **Liczba** zacznij od 47. Zmień podstawę na 15, później na 12. Porównaj liczbę cyfr, liczbę podwojeń przy kodowaniu i rzeczywisty koszt odczytu.
- Ustaw 12 jako liczbę, a 4 jako podstawę. Wykonaj jeden blok. Włącz wymóg spadku i powtórz. W obu przypadkach pozostaje ta sama wiadomość liczbowa.
- W trybie **Tekst** wybierz „ANIA”. Po ośmiu blokach powinny być widoczne „AN”, a licznik pokaże 47 kroków do końca.
- Zamiast „AI” wpisz „AI ” ze spacją. Zwróć uwagę, ile bloków przybyło.

Limity formularza to 24 cyfry wejściowe lub 24 bajty tekstu UTF-8. Wynikające z nich ograniczenia dotyczą wyłącznie interfejsu. W trybie tekstowym obowiązuje stała podstawa 4 i podstawowy wariant. Strona nie wysyła zapytań sieciowych, nie odczytuje schowka ani nie korzysta z magazynu przeglądarki. Używa wyłącznie tego, co wpiszesz. Nie używaj poufnych wiadomości jako przykładów.

## Powtarzanie obliczeń

Polecenia wydawaj z głównego katalogu zaufanej kopii repozytorium. Do obliczeń matematycznych wystarcza standardowa biblioteka Pythona 3.9 lub nowszego. Uruchomienie `-B` wyłącza zapis plików pamięci podręcznej Pythona.

```sh
python3 -B collatz_kod.py
python3 -B eksperymenty.py
python3 -B -m unittest discover -s testy -v
```

Na Windows odpowiednik pierwszego polecenia to `py -3 -B collatz_kod.py`. Analogicznie zamień początek pozostałych poleceń.

Jeśli masz już środowisko Node.js, możesz dodatkowo sprawdzić, czy funkcje z lokalnego pliku HTML liczą to samo co Python.

```sh
python3 -B -m testy.sprawdz_html
```

Ostatnia próba uruchamia lokalny proces `node` i przekazuje mu część obliczeniową strony oraz zestaw przypadków. Obejmuje 1298 przykładów liczbowych i 13 tekstowych. Sprawdza rachunki, w tym polskie znaki i emoji. Nie sprawdza wyglądu w przeglądarce. Nie jest potrzebna do korzystania z laboratorium.

### Który plik odpowiada za którą część?

| Pytanie | Funkcja lub plik |
|---|---|
| Jakie poprzedniki ma dana liczba? | `poprzednicy(y, granica)` w [collatz_kod.py](../collatz_kod.py) |
| Jak dopisać jedną cyfrę? | `dopisz(y, cyfra, b)` |
| Jak przeliczyć pełną wiadomość i jej kod? | `kod(n, b)` i `odczyt(x, b)` |
| Jak wykonać blok i policzyć zwykłe kroki niezależnie? | `blok(x)` oraz `zwykle_kroki(x, maks)` |
| Jak zapisać i odzyskać ciąg znaków? | `napis(tekst)` oraz `czytaj_napis(x)` |
| Jak odtworzyć eksperyment z parzystościami? | `najmniejszy_start`, `wykladnik` i `start_z_potega` w [eksperymenty.py](../eksperymenty.py) |
| Jakie przypadki brzegowe są objęte kontrolą? | [test_konstrukcji.py](../testy/test_konstrukcji.py) |
| Jak porównać obie implementacje? | [sprawdz_html.py](../testy/sprawdz_html.py) |

Wersja pierwotna programu i [PDF](../Collatz_i_podstawa_4.pdf) odpowiadają pierwszej prezentacji wyniku. Późniejsze porównanie AA–ZZ, dowód rekordu samych jedynek, dodatkowe ćwiczenia i testy są w tym repozytorium.

### Zestawy danych

Każde polecenie wypisuje tabelę na standardowe wyjście. Żadne nie nadpisuje danych. Ostatni test zgodności CSV porównuje zawartość każdej komórki z ponownym obliczeniem. Jeśli otwierasz pliki w arkuszu, importuj długie kody i słowa bitowe jako tekst, aby zachować cyfry.

| Dane | Polecenie | Co obejmują |
|---|---|---|
| [kroki.csv](../dane/kroki.csv) | `python3 -B eksperymenty.py kroki` | 48 stanów od startu „AI” do 1 |
| [pary.csv](../dane/pary.csv) | `python3 -B eksperymenty.py pary` | Wszystkie 676 uporządkowanych par A–Z |
| [podstawy.csv](../dane/podstawy.csv) | `python3 -B eksperymenty.py podstawy` | Podstawy 2–60, obie gwarancje oraz rzeczywista droga liczby 47 |
| [prefiksy.csv](../dane/prefiksy.csv) | `python3 -B eksperymenty.py prefiksy` | Maksima dla 16 382 słów długości od 1 do 13 |

### Granice prób

Pierwotny skrypt sprawdza liczby dopuszczalnych gałęzi dla podstaw od 2 do 256 w obu wariantach. Dla podstawy 4 buduje po 100 000 kodów liczb dodatnich i sprawdza relację z kodem krótszym, limit i brak kolizji. Pełny odczyt wykonuje dla oddzielnego zestawu przypadków. To ważne rozróżnienie przy interpretacji liczników.

Dodatkowe testy między innymi cofają krótkie wzory parzystości od kolejnych potęg dwójki, niezależnie od sposobu obliczania wykładnika. Dla wszystkich długości od 1 do 7 sprawdzają w ten sposób minimalność m. Dla dłuższych wzorów zastosowano osobne kontrole. Wnioskowanie dla każdego b i każdej długości opiera się na dowodach.

Funkcja `odczyt` ma limit 10 000 cyfr. W kodzie tekstu mieści to domyślnie 2499 bajtów i znacznik. Funkcja `start_z_potega` ogranicza rozmiar rozwijanej potęgi. Przekroczenie limitu programu nie przesądza o własnościach matematycznych liczby. Bardzo duże dane mogą zużyć dużo czasu i pamięci. Eksperymentuj na krótkich wejściach.

## Ćwiczenia

<details>
<summary>1. Jak zakodować 10 w podstawie 4? Najpierw spróbuj bez programu.</summary>

$10=22_4$. Pierwsza dwójka daje 85. Dla 85 kolejne wykładniki to 2, 6, 8, 12. Druga dwójka ma indeks 2, a więc wybiera 8. Otrzymujemy $(2^8\cdot85-1)/3=7253$. Droga powrotna to 7253 → 85 → 1, czyli 18 zwykłych kroków.

</details>

<details>
<summary>2. Czy każdy kod czwórkowy musi być większy od następnego?</summary>

Nie. Dla liczby 12 podstawowy kod to 227, a $3\cdot227+1=682=2\cdot341$. Wartość rośnie, choć z `30` zostaje `3`. Dopiero wariant malejący odrzuca tę możliwość.

</details>

<details>
<summary>3. Dlaczego kod samego pustego napisu wynosi 5, a kod zera wynosi 1?</summary>

Pusty napis wciąż zawiera znacznik 1. To jednocyfrowa wiadomość liczbowa 1. Liczba 0 reprezentuje stan po usunięciu wszystkich cyfr, także znacznika.

</details>

<details>
<summary>4. Co się stanie po zamianie dwóch cyfr przypisanych gałęziom?</summary>

Jeśli w określonym węźle zamienimy etykiety gałęzi 0 i 1 oraz zmienimy odpowiednio dekoder, kod pozostanie odwracalny. Zbiór wykorzystywanych gałęzi może zostać ten sam, dlatego granica kosztu pozostaje taka sama. Droga konkretnej wiadomości może się zmienić. To jedna z przyczyn, dla których 47 zależy od konwencji.

</details>

<details>
<summary>5. Czy zapis z samych 47 jedynek wymaga wypisania olbrzymiej liczby?</summary>

Do podania wykładnika wystarcza $3^{46}$. Można porównać `wykladnik("1"*47)` z `3**46`. Wystarczy policzyć reszty. Nie próbuj rozwijać potęgi dwójki o takim wykładniku. Oddzielny limit w programie chroni przed taką próbą.

</details>

## Co jeszcze można zbadać

- Jak zmieni się zwycięska podstawa przy minimalizacji średniego kosztu dla ustalonego zbioru wiadomości? Najpierw trzeba wskazać zbiór i sposób ważenia.
- Jaki jest najlepszy koszt **całej** drogi dla ustalonej długości, gdy wolno zmieniać kolejność cyfr w różnych węzłach? Najdroższe bloki nie muszą leżeć na tej samej drodze.
- Jak uwzględnić rozmiar liczb i koszt obliczeń na wielu bitach? Dobrym początkiem jest zestawienie `x.bit_length()` z liczbą kroków.
- Które dodatnie liczby można rozpoznać jako kody bez pełnego odczytu? Podzielność przez 3 daje pierwszy prosty filtr. Nie rozstrzyga wszystkich przypadków.

To pytania do dalszych doświadczeń. Nie zakładamy, że są otwartymi problemami literatury.

## Źródła i granice pierwszeństwa

1. Olivier Rozier, [Parity Sequences of the 3x+1 Map on the 2-adic Integers and Euclidean Embedding](https://math.colgate.edu/~integers/t8/t8.pdf), *Integers* 19 (2019), A8. Definicja 1 oraz komentarz po niej omawiają zależność między początkowymi parzystościami a klasami reszt modulo potęgi 2.
2. Emre Yolcu, Scott Aaronson i Marijn J. H. Heule, [An Automated Approach to the Collatz Conjecture](https://www.cs.cmu.edu/~mheule/publications/collatz.pdf), część 4.4. Przejście od wartości nieparzystej do kolejnej nieparzystej to znana funkcja Syracuse.
3. Tristan Stérin, [Six Tiles: From Collatz Sequences to Algorithmic DNA Origami](https://mural.maynoothuniversity.ie/id/eprint/19476/), rozprawa doktorska, 2023. Część 1.6, szczególnie lemat 1.72 i twierdzenie 1.73, daje kontekst dla konstruowania poprzedników o wskazanym początku trajektorii.
4. [OEIS A287319](https://oeis.org/A287319). Przykłady 1, 3, 151, 26 512 143 i dalsze liczby ze szczególnej rodziny omawianej w rozdziale 02.

Powyższe pozycje dokumentują tło. Dla zdefiniowanego tu zadania minimalizacji podajemy samodzielny argument, który można sprawdzić bez odwołań do autorytetu modelu lub źródeł. Nie przeprowadzono pełnego przeglądu pierwszeństwa ani zewnętrznej recenzji matematycznej.

[Powrót do początku](../README.md)

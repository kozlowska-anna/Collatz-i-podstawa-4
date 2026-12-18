[Spis treści](../README.md) · [Dalej · Parzystość](02-parzystosc.md)

# 01. Od dziesięciu palców do kasowania cyfr

*18 grudnia 2026 r. · Zapis decyzji matematycznych i doświadczeń*

Początek był prosty. Jeśli przywykliśmy do dziesięciu cyfr, może część trudnych zagadek wyglądałaby inaczej dla inteligencji swobodnie zmieniającej podstawę? Padły propozycje 12, 15, 16 i 60. Potem pytanie stało się bardziej wymagające.

> Znajdź sposób przedstawienia liczb, który jest najwygodniejszy dla ciebie. Nie musisz uwzględniać ludzkiej intuicji, anatomii ani historii matematyki. Dopiero po dokonaniu odkrycia spróbuj je przetłumaczyć na nasz język i przedstawić sprawdzalny dowód.

Poniższe notatki porządkują doświadczenia według pytań, które da się samodzielnie sprawdzić. Oddzielamy decyzje projektowe od tego, co później wynikało z nich matematycznie. Kolejność rozdziałów służy nauce. To rekonstrukcja eksperymentu, bez dosłownego zapisu rozmowy.

## 1. Co w ogóle daje zmiana podstawy?

Weźmy ułamek $1/3$. W podstawie 10 rozwinięcie jest nieskończone. W podstawie 12 wystarczy $0{,}4_{12}$, bo $4/12=1/3$. W podstawie 15 cyfrą po przecinku jest 5. W podstawie 60 jest nią pojedyncza cyfra o wartości 20.

To można rozstrzygnąć bez wypisywania rozwinięć. Ułamek w postaci nieskracalnej $p/q$ ma w podstawie $b$ najwyżej $k$ cyfr po przecinku dokładnie wtedy, gdy $q$ dzieli $b^k$. Po pomnożeniu przez $b^k$ musi zniknąć cały mianownik.

**Decyzja.** Wygodę zapisu mierzymy względem czynności. Dla trzecich części ważna jest podzielność przez 3. Dla dzielenia przez dwa szukamy innej własności. Nie ma powodu, by model językowy miał jedną naturalnie najlepszą podstawę. W tym doświadczeniu można porównać koszty matematyczne, niezależnie od sprzętu i tokenizacji.

## 2. Dlaczego Collatz?

Prosta reguła wystarczy, żeby oddzielić zapis od zachowania. Dla liczby parzystej dzielimy ją przez 2. Dla nieparzystej obliczamy $3x+1$. Pytanie hipotezy brzmi, czy dla każdego dodatniego startu kiedykolwiek trafimy do 1.

Wystarczy porównać trzy wersje ruchu. Od tej chwili zawsze zaznaczamy, której używamy.

| Wersja | Co liczy się jako jeden ruch | Przebieg od 13 do pierwszej 1 |
|---|---|---|
| Zwykła $C$ | Jedno $3x+1$ albo jedno dzielenie | 13 → 40 → 20 → 10 → 5 → 16 → 8 → 4 → 2 → 1 |
| Skrócona $T$ | Po $3x+1$ od razu jedno dzielenie. Parzyste dzielimy raz | 13 → 20 → 10 → 5 → 8 → 4 → 2 → 1 |
| Od nieparzystej do nieparzystej $S$ | Jedno $3x+1$ i wszystkie kolejne dzielenia | 13 → 5 → 1 |

Dla jednej drogi można więc otrzymać 9 kroków, 7 ruchów albo 2 bloki. W szczególności „47 kroków” w rozdziale 05 oznacza zwykłą regułę $C$.

## 3. Ile przyszłości kryje ostatnia cyfra?

W systemie binarnym `101000`, `10100`, `1010`, `101` to kolejno 40, 20, 10, 5. Dzielenie parzystej przez dwa usuwa jedno zero. Czy z końcówki liczby można również przewidzieć działanie na liczbach nieparzystych?

Dla skróconej reguły $T$ znakomicie nadaje się do tego liczba czynników 2 w podstawie. Oznaczamy ją przez $v_2(b)$. Dla przykładu $60=2^2\cdot15$, więc $v_2(60)=2$.

| Podstawa | Co najmniej tyle kolejnych parzystości $T$ znamy z jednej ostatniej cyfry | Z trzech ostatnich cyfr |
|---:|---:|---:|
| 2 | 1 | 3 |
| 10 | 1 | 3 |
| 12 | 2 | 6 |
| 15 | 0 | 0 |
| 16 | 4 | 12 |
| 60 | 2 | 6 |

Dwie liczby z tym samym końcem długości $d$ różnią się o wielokrotność $b^d$. Dopóki różnica jest parzysta, ruch $T$ w obu przypadkach używa tej samej reguły. Różnicę dzielimy przez 2 lub mnożymy przez 3 i dzielimy przez 2. W obu przypadkach znika dokładnie jeden czynnik 2. Gwarancja wynosi więc $d\,v_2(b)$. Przy różnicy dokładnie $b^d$ następna parzystość już się różni.

**Wniosek.** W tej konkurencji wśród podanych podstaw prowadzi 16. Cztery pojawi się później po zmianie zadania. To pierwszy test, czy wybór podstawy zależy od tego, co mierzymy.

## 4. A gdyby zapisywać liczbę jej przyszłymi ruchami?

Przy każdym ruchu $T$ zapisujemy 0 dla liczby parzystej, 1 dla nieparzystej. Zamiast pytać, jaki wzór wytworzy dana liczba, wybieramy wzór i szukamy początku. Dla czterech bajtów „ANIA” znaleźliśmy 376 223 786. Po 32 ruchach odczytaliśmy wszystkie litery i została liczba 15 518.

**Ograniczenie.** Skończony początek trajektorii pozostawia nieskończenie wiele możliwych startów. Sam prefiks nie daje obietnicy, co stanie się po jego odczytaniu.

**Następna próba.** Zażądaliśmy, żeby po odczytaniu wzoru została od razu potęga dwójki. Wówczas dojście do 1 jest pewne. Dla „AI” wystarczyło 8 837 162. Dla „ANIA” najmniejszy taki start ma 21 838 cyfr dziesiętnych. Szczegóły i dowód dla dowolnego skończonego wzoru zawiera [rozdział 02](02-parzystosc.md).

## 5. Jak zapewnić koniec bez tak długiej końcówki?

Zmieniliśmy jednostkę zapisu. Teraz jedna cyfra oznacza wybór jednego z poprzedników liczby nieparzystej. Zamiast planować wszystkie bity parzystości naraz, dopisujemy pojedyncze cyfry, zaczynając od znanego zakończenia.

| Wymaganie | Co daje | Jaki ma koszt |
|---|---|---|
| $E(0)=1$ | Wiadomo, gdzie zatrzymać odczyt | Nie wolno użyć pętli 1 → 1 jako cyfry |
| Różne wejścia mają różne kody | Odczyt jest jednoznaczny | Trzeba znaleźć różne gałęzie dla każdej cyfry |
| Jeden blok usuwa jedną cyfrę | Liczba bloków wynika z długości zapisu | Ograniczamy dopuszczalne sposoby kodowania |
| Każdy kod można przedłużyć | Działamy dla dowolnej długości | Odpadają wielokrotności 3 |
| Rosnący porządek wykładników | Da się odtworzyć dokładnie te same liczby | Inna kolejność może zmienić konkretne wyniki |
| Osobna próba z wymogiem spadku | Można oddzielić krótki odczyt od monotoniczności | Najgorszy blok potrzebuje o jedno dzielenie więcej |

Najpierw można spróbować dwóch gałęzi. Dla końca 5 są dostępne m.in. 13 i 53. Obie liczby prowadzą do 5, ale mają różne drogi. Skoro można wybierać spośród dwóch, można też zapytać o trzy, cztery i sześćdziesiąt. Tak wracamy do pytania o podstawę.

## 6. Co nazywamy najwygodniejszym?

Minimalizujemy największą liczbę zwykłych kroków na **jeden blok**, podzieloną przez $\log_2 b$. To pojemność jednej cyfry z alfabetu o $b$ symbolach. Dla $b=4$ cyfra niesie dwa bity. Dla $b=3$ liczba $\log_2 3$ jest miarą pojemności, a nie fizyczną długością pojedynczego słowa w pamięci.

Zależy nam na gwarancji niezależnej od danych. Nie zakładamy rozkładu prawdopodobieństwa wejść. Nie mierzymy czasu procesora, objętości plików, kosztu zakodowania ani najlepszego łącznego kosztu całej drogi. Wybór miary to część projektu. Po jej ustaleniu wynik daje się już udowodnić.

**Próba kontrolna.** Dla liczby 47 podstawa 15 kosztuje 19 kroków, a podstawa 4 kosztuje 35. Dla gwarancji na pojedynczą cyfrę w przeliczeniu na bit kolejność jest odwrotna. To dobry sposób, żeby zauważyć różnicę między twierdzeniem a wygodą w jednym konkretnym zadaniu.

## 7. Gdzie wchodzi 47?

Liczba 47 była już wcześniej motywem serialowym, więc wybraliśmy ją jako przykład liczbowy. Dopiero przy kodowaniu tekstów pojawiła się ponownie jako liczba kroków dla „AI”. Nie jest parametrem algorytmu. Po zauważeniu wyniku dołączyliśmy go do testów jako oczekiwaną wartość.

Przy przygotowaniu repozytorium wykonaliśmy dodatkową kontrolę dla wszystkich par wielkich liter od AA do ZZ. Jej wynik i konsekwencje dla „ANIA” są w [aktach liczby 47](05-liczba-47.md).

[Do konstrukcji bez dygresji](03-konstrukcja.md) · [Cała pierwsza próba](02-parzystosc.md)

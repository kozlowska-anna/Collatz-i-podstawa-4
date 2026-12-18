[Spis treści](../README.md) · [Wstecz · Decyzje](01-decyzje.md) · [Dalej · Konstrukcja](03-konstrukcja.md)

# 02. Czy można wybrać przyszłe ruchy liczby?

To pierwsze doświadczenie. Poniżej używamy wyłącznie skróconego przekształcenia $T$. Późniejszy kod czwórkowy używa innej reguły odczytu. Stąd dwa różne wyniki dla „AI”.

$$
T(x)=\begin{cases}
x/2 & x\ \text{parzyste},\\
(3x+1)/2 & x\ \text{nieparzyste}.
\end{cases}
$$

Przed każdym ruchem zapisujemy parzystość bieżącego wyrazu. Nawet jeśli trafimy do 1, możemy dalej stosować $T$, wtedy 1 i 2 występują na przemian. Ma to znaczenie dla słów takich jak `10`.

## Najpierw spróbuj na kartce

Liczby 7 i 151 mają ten sam początek `111`.

| Start | Po 1 ruchu | Po 2 ruchach | Po 3 ruchach |
|---:|---:|---:|---:|
| 7 | 11 | 17 | 26 |
| 151 | 227 | 341 | 512 |

W każdym wierszu pierwsze trzy liczby są nieparzyste. W drugim wierszu po odczytaniu trzech bitów zostaje $512=2^9$, więc wystarczy już tylko dzielić przez 2. To dodatkowe wymaganie będzie nas kosztować większy start.

## A. Każde słowo długości k występuje

Jeśli dwa starty różnią się o wielokrotność $2^k$, mają jednakowe pierwsze $k$ parzystości. Przy każdej wspólnej regule różnica jest dzielona przez 2 i ewentualnie mnożona przez nieparzyste 3. Odwrotnie, jeśli pierwsze $k$ parzystości są zgodne, różnica po tych ruchach wynosi $3^r$ razy różnica startów podzielona przez $2^k$, gdzie $r$ liczy jedynki. Całkowitość wyniku wymusza podzielność różnicy startów przez $2^k$.

Jest dokładnie $2^k$ klas reszt i tyle samo słów. Różne klasy dają różne słowa. Zatem każde słowo wyznacza dokładnie jedną klasę. Wśród liczb od 1 do $2^k$ ma jednego reprezentanta. Liczba $k$ bitów rozróżnia wszystkie możliwe początki i żaden krótszy zapis stałej długości tego nie zrobi.

## B. Jak policzyć start bez przeglądania liczb

Po $i$ ruchach chcemy mieć wyrażenie

$$
T^i(n)=\frac{3^{r_i} n+c_i}{2^i}.
$$

Zaczynamy od $r_0=c_0=0$. Czytamy bity od lewej z indeksem $i$ zaczynającym się od zera. Po zerze pozostawiamy $r,c$ bez zmian. Po jedynce zwiększamy $r$ o 1 i zastępujemy $c$ przez $3c+2^i$. Dostajemy to wprost po wstawieniu dotychczasowego ułamka do wzoru na $T$.

Na końcu $2^k$ musi dzielić $3^r n+c$. Ponieważ $3^r$ jest nieparzyste, ma odwrotność modulo $2^k$. Zatem

$$
n\equiv -c(3^r)^{-1}\pmod{2^k}.
$$

Z części A wiemy, że słowo istnieje. Kongruencja ma dokładnie jedną klasę rozwiązań, więc jest to szukana klasa. Dla reszty zero jako najmniejszy dodatni start bierzemy $2^k$.

Dla `111` dostajemy kolejno $c=1,5,19$ oraz $r=3$. Każdy dodatni start równy 7 modulo 8 działa. W szczególności $151=7+18\cdot8$.

## C. Silniejsze żądanie. Po słowie ma zostać potęga dwójki

**Twierdzenie.** Dla dowolnego skończonego słowa istnieje nieskończenie wiele dodatnich startów, które realizują to słowo, a natychmiast po nim mają wartość $2^m$ dla pewnego $m\ge0$. Dla każdego z tych startów mamy gwarancję dojścia do 1.

Dla samych zer wystarczy wziąć $n=2^{k+m}$. Dla $r>0$ rozwiązujemy

$$
2^{k+m}\equiv c\pmod{3^r},\qquad
n=\frac{2^{k+m}-c}{3^r}.
$$

Po ostatniej jedynce $c$ daje modulo 3 resztę pewnej potęgi dwójki, a zera już tego nie zmieniają. Stąd $3\nmid c$.

### Dlaczego wykładnik zawsze się znajdzie?

Potęgi dwójki modulo $3^r$ przebiegają wszystkie reszty niepodzielne przez 3. Oto krótki dowód.

1. Modulo 3 okres wynosi 2, a $2^2=1+3$.
2. Jeśli $2^p=1+u3^j$ i $3\nmid u$, to po podniesieniu do sześcianu otrzymujemy $2^{3p}=1+v3^{j+1}$, gdzie $v\equiv u\pmod3$. Wynika to z rozwinięcia sześcianu.
3. Jeżeli $p$ było okresem minimalnym modulo $3^j$, nowy okres musi być jego wielokrotnością i dzielić $3p$. Samo $p$ już nie wystarcza. Pozostaje $3p$.

Indukcja daje okres $2\cdot3^{r-1}$. Tyle jest właśnie reszt niepodzielnych przez 3, a w jednym okresie żadna z nich się nie powtarza. Istnieje więc jedna klasa wykładników $m$ modulo ten okres. Dodawanie całych okresów daje kolejne rozwiązania.

Otrzymane całkowite $n$ należy do właściwej klasy modulo $2^k$, więc wykonuje zadane ruchy. Ten argument o parzystościach działa również dla całkowitych startów niedodatnich. Z nich $T$ nigdy nie wychodzi powyżej zera, a tu wynik $2^m$ jest dodatni. Zatem $n>0$. Jeśli chcemy zapewnić, by przed końcem słowa nie pojawiła się 1, wybierzmy rozwiązanie z $m\ge2$. Po wejściu w cykl 1, 2 nie dałoby się dojść do wartości co najmniej 4.

### Jak to liczy program?

Funkcja `wykladnik` w [eksperymenty.py](../eksperymenty.py) dobiera najpierw parzystość wykładnika. Przy przejściu od $3^j$ do $3^{j+1}$ sprawdza tylko trzy możliwości, dodając zero, jeden lub dwa dotychczasowe okresy. Wystarczają reszty z dzielenia. Pełną liczbę rozwija dopiero `start_z_potega`, z limitem rozmiaru.

## D. Który wzór wymaga najdłuższego końcowego dzielenia?

Dla każdego niepustego słowa długości $k$ bierzemy najmniejsze $m\ge0$, przy którym po $k$ ruchach pojawia się $2^m$. [Wyczerpujący test do długości 13](../dane/prefiksy.csv) wskazał same jedynki. Możemy to udowodnić dla każdego $k$.

Dla $k$ jedynek przydatne jest przesunięcie o 1. Na gałęzi nieparzystej $T(x)+1=3(x+1)/2$. Po $k$ takich ruchach

$$
n=2^k\frac{2^m+1}{3^k}-1.
$$

Potrzebujemy $2^m\equiv-1\pmod{3^k}$. W połowie okresu potęga ma kwadrat równy 1, sama jednak nie jest równa 1 modulo $3^k$. Jedynymi pierwiastkami jedynki są tu $1$ i $-1$, ponieważ $z-1$ i $z+1$ nie mogą oba dzielić się przez 3. Najmniejszy wykładnik to więc $3^{k-1}$.

Dla innego słowa $r<k$. Jeśli $r=0$, wystarcza $m=0$. W przeciwnym razie najmniejszy wykładnik jest mniejszy od okresu $2\cdot3^{r-1}\le2\cdot3^{k-2}<3^{k-1}$. To dowodzi również jednoznaczności rekordu.

| Słowo | Najmniejszy start z natychmiastową potęgą | Wykładnik m |
|---|---:|---:|
| `11` | 3 | 3 |
| `111` | 151 | 9 |
| `1111` | 26 512 143 | 27 |
| `11111` | 318 400 215 865 581 346 424 671 | 81 |

Przypadek samych jedynek pojawia się również w [OEIS A287319](https://oeis.org/A287319). Tutaj porównujemy go ze wszystkimi pozostałymi słowami tej samej długości.

## E. Przenosimy litery do parzystości

Każdy bajt UTF-8 zapisujemy od najbardziej znaczącego bitu. Dla „ANIA” to `01000001 01001110 01001001 01000001`.

| Właściwość | AI | ANIA |
|---|---:|---:|
| Liczba bitów $k$ | 16 | 32 |
| Liczba jedynek $r$ | 5 | 11 |
| Stała $c$ | 53 282 | 2 387 480 786 |
| Najmniejszy start bez wymogu potęgi | 55 338 | 376 223 786 |
| Wartość po $k$ ruchach z tego startu | 206 | 15 518 |
| Najmniejsze $m$ z wymogiem potęgi | 15 | 72 529 |

Dla „AI” w drugim wariancie $n=(2^{31}-53282)/243=8837162$. Dla „ANIA” otrzymujemy

$$
n=\frac{2^{72561}-2387480786}{177147}.
$$

To 21 838 cyfr dziesiętnych. Da się to sprawdzić dokładnie przez porównanie z $10^{21837}$ i $10^{21838}$ bez zamiany na długi tekst. Właśnie tu pojawia się powód do zmiany podejścia. Chcemy znać koniec i mieć ograniczony lokalny koszt dopisania symbolu.

[Przejdź do innego sposobu kodowania](03-konstrukcja.md) · [Źródła i reprodukcja](06-warsztat.md)

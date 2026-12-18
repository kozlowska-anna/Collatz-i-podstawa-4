[Spis treści](../README.md) · [Wstecz · Parzystość](02-parzystosc.md) · [Dalej · Dowód](04-dowod.md)

# 03. Jak zbudować liczbę, która oddaje po jednej cyfrze

Potrzebne będą kartka i trzy działania. Umiemy pomnożyć przez 2, odjąć 1 i podzielić przez 3. Zaczniemy od końca, czyli od jedynki.

## Najpierw najmniejszy przykład

Weźmy 5. Które nieparzyste liczby po jednym bloku prowadzą do 5? Aby się tego dowiedzieć, wielokrotnie podwajamy 5. Każdy uzyskany wynik traktujemy jako możliwe $3x+1$.

| Dzieleń w drodze powrotnej | Wynik podwajania | Kandydat na x | Decyzja |
|---:|---:|---:|---|
| 1 | 10 | 3 | Prowadzi do 5, ale nie można go dalej rozbudować |
| 2 | 20 | 19/3 | Ułamek |
| 3 | 40 | 13 | Przyjmujemy |
| 4 | 80 | 79/3 | Ułamek |
| 5 | 160 | 53 | Przyjmujemy |
| 6 | 320 | 319/3 | Ułamek |

Dlaczego odpada trójka? Zachodzi $3\cdot3+1=10$, więc blok rzeczywiście prowadzi z 3 do 5. Ale gdyby blok miał zakończyć się na 3, pewna liczba $3z+1$ musiałaby się równać $3\cdot2^e$. Lewa strona daje resztę 1 z dzielenia przez 3, prawa daje 0. Taka droga nie istnieje. Każdy użyty kod musi pozwolić na dopisanie następnej cyfry, także po wielu dalszych dopisaniach.

## Ogólny przepis

Niech $n$ oznacza wiadomość liczbową, $y$ kod dotychczas zapisanej części, a $x$ kod po dopisaniu jednej cyfry. Podstawę $b\ge2$ ustalamy przed kodowaniem. Gdy zaczynamy, $y=1$ oznacza pusty zapis, czyli liczbę zero.

1. Próbujemy kolejno $e=1,2,3,\ldots$ i obliczamy $x=(2^e y-1)/3$.
2. Przyjmujemy wyłącznie całkowite $x>1$ niepodzielne przez 3. Takie x są automatycznie nieparzyste. Jeśli wybieramy wersję malejącą, wymagamy dodatkowo $x>y$.
3. Dla $y=1$ numerujemy zaakceptowane wyniki cyframi od 1 do $b-1$. Pierwsza cyfra dodatniej liczby nie może być zerem. Dla każdego innego y numerujemy je od 0 do $b-1$.
4. Wybieramy wynik należący do dopisywanej cyfry. Zastępujemy nim y i powtarzamy procedurę.

Cyfry wejściowe czytamy od lewej do prawej. Zapisane odczytujemy od prawej do lewej. Przejście w jedną stronę dopisuje cyfrę, a w drugą ją usuwa. Dla liczby 0 zwracamy bezpośrednio 1.

## Szybki test z resztami

Od liczby $2^e y$ odejmujemy 1. Wynik ma się dzielić przez 3, lecz nie przez 9. Zatem przed odjęciem jedynki dopuszczalne reszty modulo 9 to dokładnie **4 i 7**. Kolejne potęgi 2 modulo 9 tworzą powtarzającą się szóstkę $2,4,8,7,5,1$. Mnożymy ją przez resztę y i ponownie bierzemy reszty.

| y modulo 9 | Reszty kolejnych iloczynów dla e od 1 do 6 | Przyjęte e w pierwszym okresie |
|---:|---|---|
| 1 | 2, **4**, 8, **7**, 5, 1 | 2, 4 |
| 2 | **4**, 8, **7**, 5, 1, 2 | 1, 3 |
| 4 | 8, **7**, 5, 1, 2, **4** | 2, 6 |
| 5 | 1, 2, **4**, 8, **7**, 5 | 3, 5 |
| 7 | 5, 1, 2, **4**, 8, **7** | 4, 6 |
| 8 | **7**, 5, 1, 2, **4**, 8 | 1, 5 |

Do obu wartości e dodajemy kolejno 6, 12, 18 itd. Wyjątkiem jest $y=1,e=2$, które daje ponownie 1. Pomijamy tylko tę parę. Dla $y=19$ wykładnik 2 jest już dozwolony.

## Pełne kodowanie 47

Najpierw dzielimy 47 przez 4 z resztą. Otrzymujemy 11 i resztę 3. Potem 2 i resztę 3. Na koniec 0 i resztę 2. Czytając reszty od końca, dostajemy `233`.

W tabeli pogrubiono wybraną opcję. W komórkach podano pary $(e,x)$.

| Obecny kod y | Cyfra 0 | Cyfra 1 | Cyfra 2 | Cyfra 3 |
|---:|---|---|---|---|
| 1 | niedozwolona | (4, 5) | **(8, 85)** | (10, 341) |
| 85 | (2, 113) | (6, 1813) | (8, 7253) | **(12, 116053)** |
| 116 053 | (4, 618949) | (6, 2475797) | (10, 39612757) | **(12, 158451029)** |

Przy pierwszej cyfrze wybieramy $(2^8-1)/3=85$. Przy drugiej $(2^{12}\cdot85-1)/3=116053$. Przy trzeciej $(2^{12}\cdot116053-1)/3=158451029$.

## Odczyt bez znajomości 47

Zaczynamy od 158 451 029 i znamy tylko podstawę, wariant i regułę numerowania.

| Start x | $3x+1$ | Liczba dzieleń e | Następna nieparzysta y | Pozycja e na liście dla y |
|---:|---:|---:|---:|---:|
| 158 451 029 | 475 353 088 | 12 | 116 053 | 3 |
| 116 053 | 348 160 | 12 | 85 | 3 |
| 85 | 256 | 8 | 1 | 2 |

W pierwszym wierszu reszta $116053\bmod9=7$. Możliwe wykładniki to 4, 6, 10, 12. Numerujemy od zera, więc 12 odpowiada cyfrze 3. W ostatnim wierszu numerujemy od jedynki.

Kolejność odczytu to `3, 3, 2`. Pierwszą cyfrę mnożymy przez $4^0$, drugą przez $4^1$, trzecią przez $4^2$. Otrzymujemy $3+12+32=47$. Wykonaliśmy trzy bloki, czyli $(1+12)+(1+12)+(1+8)=35$ zwykłych kroków.

## Dwie pułapki

**Krótki zapis może chwilowo rosnąć.** Dla $12=30_4$ dostajemy 227 → 341 → 1. Zapis skraca się, choć 341 jest większe od 227. W wariancie malejącym odrzucamy wykładnik 1. Ta sama wiadomość dostaje wtedy kod 3637 i drogę 3637 → 341 → 1.

**Dojście do 1 nie wystarcza do uznania liczby za kod.** Na przykład 3 dochodzi do 1, ale nigdy nie będzie kodem w tym modelu. Ciekawszy przykład to 5461. Nie dzieli się przez 3, a $3x+1=2^{14}$. Jest to legalny poprzednik 1, lecz nasza numeracja w podstawie 4 wykorzystuje w korzeniu tylko 5, 85 i 341. Dla podstawy 5 zostaje miejsce również dla 5461.

## Sprawdzenie w Pythonie

```python
from collatz_kod import kod, odczyt, poprzednicy

print(list(poprzednicy(85, 12)))
print(kod(47))
print(odczyt(158451029))
print(kod(12), kod(12, maleje=True))
```

Pierwszy wynik to lista par `(e, x)`. Funkcja `odczyt` zwraca liczbę i listę wierszy `(x, cyfra, e, y)`. Dekoder musi znać tę samą podstawę i ten sam wariant co koder.

[Dalej · Dlaczego wystarczy 12 dzieleń i czemu 11 jest za mało](04-dowod.md)

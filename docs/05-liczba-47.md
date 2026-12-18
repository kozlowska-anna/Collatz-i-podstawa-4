[Spis treści](../README.md) · [Wstecz · Dowód](04-dowod.md) · [Dalej · Warsztat](06-warsztat.md)

# 05. Akta liczby 47

> Ta liczba 47 była nam pisana już przed rozpoczęciem serialu. Przypadek? Nie sądzę. 😅🤗

47 pojawiła się w serialu wcześniej niż ten eksperyment. Dlatego trafiła do niego jako przykład liczby do zakodowania. Potem wróciła z drugiej strony, jako wynik liczenia kroków dla dwóch liter „AI”. Warto zachować i żart, i dokładną procedurę.

## Pięć pytań, pięć różnych startów

| Pytanie | Liczba startowa | Zwykłe kroki do pierwszej 1 |
|---|---:|---:|
| Ile trwa zwykła droga liczby 47? | 47 | 104 |
| Ile trwa droga kodu liczby 47 w podstawie 4? | 158 451 029 | 35 |
| Ile trwa droga tekstu „47” w kodzie czwórkowym? | 1 675 603 171 | 54 |
| Ile trwa droga tekstu „AI” w kodzie czwórkowym? | 13 005 589 | **47** |
| Ile trwa droga kodu liczby 47 w podstawie 12? | 3 905 556 927 829 | **47** |

Ostatni wiersz wyszedł przy porównywaniu podstaw w trakcie przygotowywania repozytorium. Dwanaście było jedną z pierwszych propozycji w rozmowie. W tej podstawie liczba 47 ma cyfry 3 oraz 11. Po 35 dzieleniach w pierwszym bloku zostaje 341, w kolejnym potrzeba 10 dzieleń. Dwa kroki nieparzyste i 45 dzieleń dają 47.

## Umowa o zapisie tekstu

Aby drugi eksperymentator dostał te same liczby, musi znać również konwencje. Używamy podstawy 4, wariantu bez wymogu spadku i rosnącej kolejności wykładników. W korzeniu numerujemy od 1, dalej od 0.

1. Zamieniamy tekst na bajty UTF-8. Zachowujemy wielkość liter, spacje i wszystkie znaki końca wiersza.
2. Każdy bajt dzielimy na cztery dwubitowe części od najbardziej znaczącej. Każda część jest cyfrą od 0 do 3. Zostawiamy także początkowe zera.
3. Odwracamy **całą listę cyfr** i na jej lewym końcu dopisujemy cyfrę 1. Dzięki niej nigdy nie znikają zera, a odczyt ma znacznik końca.
4. Uzyskaną liczbę n kodujemy funkcją $E_4$. Po każdym bloku odzyskujemy jedną cyfrę. Cztery cyfry dają bajt. Ostatnią 1 odrzucamy jako znacznik.

Bajt i litera nie zawsze są tym samym. Litera „A” zajmuje jeden bajt, „ą” dwa, a wiele emoji cztery. Wiadomość o m bajtach zawsze zajmuje $4m+1$ bloków. Stąd wynika gwarancja najwyżej $13(4m+1)$ zwykłych kroków. Wielkość kodu może szybko rosnąć. Nie jest to szyfrowanie ani metoda kompresji danych.

## Ręczne odtworzenie „AI”

| Litera | Bajt dziesiętnie | Zapis dwójkowy | Cyfry czwórkowe |
|---|---:|---|---|
| A | 65 | `01 00 00 01` | `1001` |
| I | 73 | `01 00 10 01` | `1021` |

Otrzymujemy `10011021`. Po odwróceniu to `12011001`. Po dopisaniu znacznika mamy `112011001`, czyli $90433$ dziesiętnie. Zastosowanie przepisu z [rozdziału 03](03-konstrukcja.md) daje **13 005 589**.

Poniższą tabelę można czytać z góry na dół przy odczycie, a z dołu do góry przy kodowaniu. W każdym wierszu zachodzi $3x+1=2^e y$.

| Blok | x | e | y | Odczyt | Kroki narastająco |
|---:|---:|---:|---:|---|---:|
| 1 | 13 005 589 | 6 | 609 637 | 1 | 7 |
| 2 | 609 637 | 4 | 114 307 | 0 | 12 |
| 3 | 114 307 | 1 | 171 461 | 0 | 14 |
| 4 | 171 461 | 4 | 32 149 | 1 → A | 19 |
| 5 | 32 149 | 6 | 1 507 | 1 | 26 |
| 6 | 1 507 | 1 | 2 261 | 0 | 28 |
| 7 | 2 261 | 7 | 53 | 2 | 36 |
| 8 | 53 | 5 | 5 | 1 → I | 42 |
| 9 | 5 | 4 | 1 | znacznik 1 | **47** |

Dziewięć operacji $3x+1$ i $6+4+1+4+6+1+7+5+4=38$ dzieleń. Razem **47**. Po odczytaniu samych liter upłynęły 42 kroki. Ostatnie pięć pochodzi od znacznika. To ważne przy próbie odtworzenia wyniku z inną konwencją.

### Niezależny licznik

Ten fragment nie zna definicji kodu, podstawy 4 ani spodziewanego wyniku. Limit chroni przed niekończącą się pętlą przy zmianie startu.

```python
x = 13_005_589
for k in range(1001):
    if x == 1:
        print(k)
        break
    x = 3*x + 1 if x % 2 else x // 2
else:
    raise RuntimeError("W przyjętym limicie nie osiągnięto 1")
```

W [pełnym przebiegu](../dane/kroki.csv) są 48 wartości numerowanych od 0 do 47. Liczymy przejścia między wartościami. Nie wliczamy kolejnej pętli 1 → 4 → 2 → 1.

## Co się stanie, gdy odwrócimy litery?

„IA” ma inny kod, 12 679 957. Liczby dzieleń to kolejno 6, 4, 9, 3, 5, 1, 1, 5, 4. Suma znów wynosi 38. Przy dziewięciu blokach znów otrzymujemy 47. Nie jest to reguła dla każdej odwróconej pary. Dla przykładu „AV” daje 47, a „VA” daje 50.

Jest też ścisła zależność między „IA” i „ANIA”.

| Już odczytano | Co pozostało | Stan | Wykonano kroków | Zostało kroków |
|---|---|---:|---:|---:|
| jeszcze nic | ANIA | 531 236 098 037 573 | 0 | 93 |
| A | NIA | 5 252 700 676 397 | 17 | 76 |
| AN | IA | 12 679 957 | 46 | **47** |
| ANI | A | 245 | 72 | 21 |
| ANIA | sam znacznik | 5 | 88 | 5 |
| ANIA i znacznik | koniec | 1 | 93 | 0 |

**Dlaczego to musi zadziałać?** Niech $F$ oznacza kod tekstu, a $u,v$ będą tekstami. Jeśli u ma m bajtów UTF-8, to

$$
S^{4m}(F(uv))=F(v).
$$

Podczas kodowania odwróciliśmy listę cyfr. Na początku zapisaliśmy znacznik i odwrócone cyfry v, a potem odwrócone cyfry u. Usunięcie $4m$ cyfr dokładnie odtwarza stan sprzed dopisania u. Po tej chwili cały dalszy przebieg jest wspólny. W szczególności każdy tekst kończący się dokładnie na „IA” przejdzie przez 12 679 957 i będzie miał przed sobą te same ostatnie 47 kroków.

## Jak często pojawia się 47?

Po zauważeniu wyniku dla „AI” sprawdziliśmy **wszystkie 676 uporządkowanych par** wielkich liter łacińskich A–Z, z powtórzeniami, bez spacji i znaku nowego wiersza. Kod i licznik pozostały takie same. Tę kontrolę wykonano już po odkryciu zbieżności.

Dokładnie **26 z 676** par daje 47 kroków. Są to

```text
AI AV BG BT DD EH FD FP GA IA LE LP PC
PQ PT PX QU QW RH RP RQ TE TG TY UP XD
```

Przy jednostajnym losowaniu z tak zdefiniowanego zbioru to $1/26$, czyli około 3,85%. To nie jest oszacowanie prawdopodobieństwa całej historii. Wyraz „AI”, konwencje kodu i liczba, na którą zwróciliśmy uwagę, nie zostały wylosowane według takiego planu. [Wyniki każdej pary](../dane/pary.csv) można przeliczyć samodzielnie.

## Jak łatwo zmienić wynik

| Zmiana | Zwykłe kroki |
|---|---:|
| Dokładne „AI” | 47 |
| „Ai” | 49 |
| „ai” | 53 |
| „AI” i jedna spacja na końcu | 61 |
| „AI” i znak LF na końcu | 76 |
| Te same cyfry „AI”, ale kod wymagający spadku | 54 |

Czwórka wynika z twierdzenia o wybranym koszcie. Wynik 47 pochodzi z precyzyjnie ustalonej konwencji i konkretnego napisu. Związek „ANIA” z końcówką „IA” wynika ze sposobu składania kodów.

A „XD” naprawdę znalazło się na liście samo.

[Dalej · Próby do powtórzenia i ćwiczenia](06-warsztat.md)

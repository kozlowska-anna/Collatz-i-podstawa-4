[Spis treści](../README.md) · [Wstecz · Konstrukcja](03-konstrukcja.md) · [Dalej · Akta liczby 47](05-liczba-47.md)

# 04. Ile kosztuje usunięcie cyfry?

## Twierdzenie i zakres optymalizacji

Niech $b\ge2$ będzie liczbą całkowitą. Dla nieparzystego $x>0$ oznaczmy przez $e(x)$ liczbę czynników 2 w rozkładzie $3x+1$, czyli największe $e$ takie, że $2^e$ dzieli $3x+1$. Niech

$$
S(x)=\frac{3x+1}{2^{e(x)}}.
$$

Szukamy **dowolnego różnowartościowego** przypisania $E$ z nieujemnych liczb całkowitych w dodatnie nieparzyste liczby całkowite, które spełnia

$$
E(0)=1,\qquad
S(E(n))=E(\lfloor n/b\rfloor)\quad\text{dla każdego }n>0.
$$

Wolno dowolnie zmieniać kolejność cyfr i wybierać różne gałęzie w różnych miejscach. Niedozwolone są kolizje, dodatkowe stany poza liczbą oraz zastępowanie jednego bloku kilkoma. Zapis każdej dodatniej liczby ma zwykłą postać bez zer wiodących. Odczyt kończymy w 1.

Niech $M(b)$ oznacza najmniejszą możliwą **jednolitą granicę liczby dzieleń** pośród wszystkich takich kodów. Formalnie

$$
M(b)=\min_E\sup_{n\ge1}e(E(n)).
$$

W wariancie $M_\downarrow(b)$ wymagamy jeszcze $S(E(n))<E(n)$ dla $n>0$. Ten warunek porównuje wartości nieparzyste przed i po bloku.

**Wynik.**

$$
M(b)=\begin{cases}
3b & b\ \text{parzyste},\\
3b+1 & b\ \text{nieparzyste},
\end{cases}
\qquad M_\downarrow(b)=M(b)+1.
$$

Po dodaniu jednego kroku za $3x+1$ i podzieleniu przez $\log_2 b$ w obu wariantach otrzymujemy jedyne minimum dla $b=4$.

## Lemat o rozgałęzieniach

Dla $y=E(q)$ z $q>0$ liczby $E(bq+d)$, gdzie $0\le d<b$, tworzą **b różnych** poprzedników prowadzących do y. Dla $q=0$ potrzeba $b-1$ poprzedników różnych od 1, bo dodatnia liczba nie zaczyna się zerem. Żaden kod y nie jest podzielny przez 3. W przeciwnym razie równanie $3x+1=2^e y$ nie miałoby rozwiązania.

Potencjalny poprzednik $x=(2^e y-1)/3$ jest całkowity i niepodzielny przez 3 dokładnie wtedy, gdy $2^e y$ daje resztę 4 albo 7 modulo 9. Dla $e\ge1$ liczba x jest wtedy dodatnia i nieparzysta. Ponieważ y jest nieparzyste, wykładnik jest dokładny. Jedyny przypadek $x=1$ to $y=1,e=2$. Wykluczamy go.

W każdym wierszu poniżej kolejne wykładniki uzyskujemy, dodając wielokrotności 6 do obu liczb. [Pełna tabela iloczynów](03-konstrukcja.md) pozwala odtworzyć wynik.

| $y\bmod 9$ | e od 1 do 6 | e od 2 do 7 w wariancie malejącym |
|---:|---|---|
| 1 | 2, 4 | 2, 4 |
| 2 | 1, 3 | 3, 7 |
| 4 | 2, 6 | 2, 6 |
| 5 | 3, 5 | 3, 5 |
| 7 | 4, 6 | 4, 6 |
| 8 | 1, 5 | 5, 7 |

Wyjątek $y=1,e=2$ odejmujemy oddzielnie. Tabela pokazuje możliwe **lokalne** przedłużenia. Gdy wykażemy, że każdy dopuszczalny węzeł ma ich dostatecznie wiele, będziemy mogli budować kod dowolnej długości.

## Dowód I. Bez warunku spadku

### Górna granica

- Jeśli $b=2r$, wykładniki od 1 do $6r$ zawierają r pełnych okresów. Każdy daje dwa wybory, razem b.
- Jeśli $b=2r+1$, po r pełnych okresach dokładamy cztery pozycje, do $6r+4$ włącznie. W każdym wierszu tabeli przynajmniej jedna z pozycji od 1 do 4 jest dozwolona. Otrzymujemy co najmniej b wyborów.

W korzeniu tracimy jedną pozycję i potrzebujemy o jeden wybór mniej. W każdym miejscu możemy więc zastosować algorytm z rozdziału 03. Każdy wybrany poprzednik znów jest nieparzysty i niepodzielny przez 3. Indukcja po długości zapisu daje kod dla wszystkich liczb.

**Dlaczego nie wystąpi kolizja między różnymi poziomami?** Każdy krok odczytu prowadzi do ustalonego już kodu o jedną cyfrę krótszego. Kod dodatniej liczby nigdy nie jest 1. Pierwsze osiągnięcie 1 następuje więc dokładnie po tylu blokach, ile cyfr miało wejście. Dwa identyczne kody musiałyby mieć tę samą długość. Na każdym poziomie wspólny x wyznacza jednoznacznie parę $y,e$, a ta wyznacza wybraną cyfrę. Odtwarzamy identyczne wejścia.

### Dolna granica

Zabierzmy jedno dzielenie. Jeśli taki limit jest niemożliwy, każdy mniejszy też jest niemożliwy. W tabeli są liczby dostępnych opcji przy obniżonym limicie, już po usunięciu pętli w 1.

| Podstawa | Badany limit | Węzeł 1 | Węzeł 5 | Węzeł wymuszony przez 5 | Jego możliwości |
|---|---:|---:|---:|---:|---:|
| $2r$ | $6r-1$ | $b-1$ | b | 13 | $b-1$ |
| $2r+1$ | $6r+3$ | $b-1$ | b | 853 | $b-1$ |

**Parzyste b.** W pozycjach $1,\ldots,6r-1$ dla 1 dostępne są wykładniki 2 i 4 w każdym okresie, z wyjątkiem usuniętego 2 w pierwszym. Wszystkie pozostałe trzeba wykorzystać, więc wśród kodów jest $5=(2^4-1)/3$. Dla 5 dostępne są pozycje 3 i 5 w każdym okresie, razem dokładnie b. Musimy użyć także $13=(2^3\cdot5-1)/3$. Jednak 13 daje resztę 4 modulo 9. Jego pozycje to 2 i 6, a ostatniej szóstki w badanym zakresie zabrakło. Jest tylko $b-1$ możliwości.

**Nieparzyste b.** W pozycjach $1,\ldots,6r+3$ dla 1 dochodzi jedna pozycja 2 w ostatnim niepełnym okresie. Po usunięciu pętli mamy $2r=b-1$ wyborów. Ponownie wymagane jest 5. Dla 5 dostajemy $2r+1=b$ opcji, więc trzeba wykorzystać również $853=(2^9\cdot5-1)/3$. Wykładnik 9 jest dostępny już dla $b=3$. Tymczasem $853\equiv7\pmod9$. Jego pozycje 4 i 6 nie występują w końcowych trzech miejscach, co daje tylko $2r=b-1$ możliwości.

W obu przypadkach zabrakło jednej cyfry. Argument nie wymaga rosnącej numeracji gałęzi. To dowodzi ostrości.

### Sprawdź najważniejszy przypadek bez liter

Gdy $b=4$, spróbujmy zmieścić się w 11 dzieleniach.

| Węzeł | Wszystkie legalne e do 11 | Wszystkie dostępne x | Potrzeba |
|---:|---|---|---:|
| 1 | 4, 8, 10 | 5, 85, 341 | 3 |
| 5 | 3, 5, 9, 11 | 13, 53, 853, 3413 | 4 |
| 13 | 2, 6, 8 | 17, 277, 1109 | 4 |

W pierwszych dwóch wierszach nie ma żadnego zapasu. W trzecim potrzebujemy jeszcze $e=12$, co daje 17 749. Właśnie tu widać różnicę między skutecznym przepisem a dowodem, że żaden lepszy w tym modelu nie istnieje.

## Dowód II. Każdy blok ma zmniejszać kod

Warunek $x>y$ jest równoważny $(2^e-3)y>1$. Odpada $e=1$, a dla $e=2$ odpada wyłącznie pętla $y=1$. Zaczynamy zatem od wykładnika 2.

**Wystarczalność.** Dla $b=2r$ zakres od 2 do $6r+1$ zawiera r pełnych okresów. Dla $b=2r+1$ dodajemy pozycje 2, 3, 4, 5 kolejnego okresu, czyli dochodzimy do $6r+5$. Każdy wiersz zawiera przynajmniej jedną z nich. Korzeń ma prawo stracić jedną pozycję. Konstrukcja i dowód jednoznaczności działają jak wcześniej.

**Konieczność.** Obniżamy limit do wartości z pierwszego wariantu. Z prawej kolumny tabeli wykładników otrzymujemy następujące liczebności.

| Podstawa | Zakres | W 1 | W 5 | Przy reszcie 8 modulo 9 |
|---|---|---:|---:|---:|
| $2r$ | $2,\ldots,6r$ | $b-1$ | b | $b-1$ |
| $2r+1$ | $2,\ldots,6r+4$ | b | b | $b-1$ |

Dla parzystego b wybór 5 jest wymuszony. W 5 trzeba wykorzystać wszystkie b gałęzi, w tym $53=(2^5\cdot5-1)/3$. Liczba 53 ma resztę 8, więc nie da się jej rozbudować w wymagany sposób.

Dla nieparzystego b korzeń ma tylko jedną opcję zapasu. Nie można jednocześnie pominąć 5 i 341, uzyskiwanych dla 4 i 10. Wybór 5 wymusza 53, a wybór 341 prowadzi od razu do tego samego problemu, bo $341\equiv53\equiv8\pmod9$. W obu wariantach potrzebujemy o jedno dzielenie więcej niż w pierwszym twierdzeniu.

## Porównanie różnych podstaw

Minimalne koszty pojedynczego bloku w przeliczeniu na bit wynoszą

$$
K(b)=\frac{M(b)+1}{\log_2 b},\qquad
K_\downarrow(b)=\frac{M(b)+2}{\log_2 b}.
$$

Wystarczy rozpatrzyć dolne ograniczenia $f_a(t)=(3t+a)/\log_2 t$ dla $a=1,2$. Są dokładne dla parzystych podstaw. Dla $t\ge4$ obie funkcje rosną, gdyż

$$
f'_a(t)=\frac{\ln 2}{(\ln t)^2}\left(3\ln t-3-\frac{a}{t}\right)>0.
$$

Nawias jest rosnący i już dla $t=4,a=2$ jest dodatni. Można to sprawdzić bez zaokrągleń. Nierówność $\ln 2>2/3$ wynika np. z całkowania stycznej do ściśle wypukłej funkcji $1/x$ w punkcie $3/2$ na odcinku $[1,2]$.

Pozostają b równe 2 i 3. Dla 2 otrzymujemy 7 i 8. Dla 3 obie ścisłe nierówności sprawdzamy całkowitoliczbowo. Zachodzi $2^{22}>3^{13}$ oraz $2^{12}>3^7$, czyli odpowiednio $11/\log_2 3>6{,}5$ i $12/\log_2 3>7$. Dla 4 otrzymujemy 6,5 i 7. Dowód jest zakończony.

## Co dokładnie zostało wykazane?

Dla każdego naturalnego n istnieje start $E(n)$, którego przebieg znamy. Nie wynika z tego, że każda dodatnia liczba x jest którymś $E(n)$. Na przykład wszystkie wielokrotności 3 leżą poza obrazem E. Nawet przy dowolnej zmianie numeracji cyfr nie zniknie ta przeszkoda.

Dla naszych kodów funkcją mierzącą postęp jest długość pozostałego zapisu. Spada ona o 1 po każdym bloku. Umiemy ją obliczyć dla wejść, które sami skonstruowaliśmy. Rozszerzenie analogicznej miary na dowolny start wymagałoby osobnego argumentu, bez zakładania z góry dojścia do 1.

[Dalej · Dlaczego „AI” daje 47 i co zmienia odwrócenie liter](05-liczba-47.md)

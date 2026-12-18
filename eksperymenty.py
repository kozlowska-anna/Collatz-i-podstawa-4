"""Powtarzalne doświadczenia. Python 3.9+, wyłącznie biblioteka standardowa.

python3 -B eksperymenty.py
python3 -B eksperymenty.py pary
python3 -B eksperymenty.py podstawy
python3 -B eksperymenty.py kroki
python3 -B eksperymenty.py prefiksy
"""
import argparse
import csv
from collections import Counter
from itertools import product
from math import log2
from string import ascii_uppercase
import sys

from collatz_kod import kod, limit, napis, odczyt, zwykle_kroki


def skrot(x):
    """T łączy operację nieparzystą z JEDNYM następującym dzieleniem."""
    return (3*x + 1)//2 if x % 2 else x//2


def parzystosci(x, k):
    cyfry = []
    for _ in range(k):
        cyfry.append(str(x % 2))
        x = skrot(x)
    return "".join(cyfry), x


def wspolczynniki(slowo):
    """Po k ruchach T wartość ma postać (3**r * n + c) / 2**k."""
    r, c = 0, 0
    for i, bit in enumerate(slowo):
        if bit == "1":
            c = 3*c + (1 << i)
            r += 1
        elif bit != "0":
            raise ValueError("Słowo może zawierać tylko 0 i 1.")
    return r, c


def najmniejszy_start(slowo):
    """Najmniejsza dodatnia liczba z zadanym prefiksem, bez warunku końcowego."""
    r, c = wspolczynniki(slowo)
    modul = 1 << len(slowo)
    return (-c * pow(3**r, -1, modul)) % modul or modul


def wykladnik(slowo):
    """Najmniejsze m >= 0 dające dokładnie 2**m po zadanym prefiksie.

    Wyznacza sam wykładnik. Nie rozwija ogromnych potęg dwójki.
    """
    r, c = wspolczynniki(slowo)
    e, okres, modul = 0, 1, 1
    for i in range(r):
        modul *= 3
        ile = 2 if i == 0 else 3
        for j in range(ile):
            kandydat = e + j*okres
            if pow(2, len(slowo) + kandydat, modul) == c % modul:
                e = kandydat
                break
        else:
            raise ArithmeticError("Brak rozwiązania kongruencji.")
        okres *= ile
    return e


def start_z_potega(slowo, max_bitow=1_000_000):
    """Zwraca (n, m) z T**k(n) = 2**m. Ogranicza pamięć przy rozwijaniu potęgi."""
    k = len(slowo)
    if k > max_bitow:
        raise ValueError("Za długie słowo.")
    m = wykladnik(slowo)
    if k + m + 1 > max_bitow:
        raise ValueError("Zbyt duża potęga. Użyj samej funkcji wykladnik.")
    r, c = wspolczynniki(slowo)
    x, reszta = divmod((1 << (k+m)) - c, 3**r)
    if reszta or x < 1:
        raise ArithmeticError("Niepoprawny start.")
    return x, m


def pary():
    yield ("para", "kod", "bloki", "dzielenia", "kroki")
    for znaki in product(ascii_uppercase, repeat=2):
        s = "".join(znaki)
        x = napis(s)
        _, bloki = odczyt(x)
        dzielenia = sum(w[2] for w in bloki)
        kroki = zwykle_kroki(x, 13 * len(bloki))
        if dzielenia + len(bloki) != kroki:
            raise ArithmeticError(s)
        yield s, x, len(bloki), dzielenia, kroki


def podstawy():
    yield ("b", "M", "kroki_na_bit", "M_spadek", "kroki_na_bit_spadek",
           "kod_47", "bloki_47", "kroki_47")
    for b in range(2, 61):
        m, z = limit(b), limit(b, True)
        x = kod(47, b)
        k = len(odczyt(x, b)[1])
        yield (b, m, f"{(m+1)/log2(b):.6f}", z, f"{(z+1)/log2(b):.6f}",
               x, k, zwykle_kroki(x, k*(m+1)))


def kroki():
    """Przebieg dla AI bez funkcji blok() ani odczyt()."""
    yield ("numer", "wartosc", "operacja_do_tego_miejsca")
    x = napis("AI")
    yield 0, x, "start"
    for i in range(1, 9*13 + 1):
        if x == 1:
            return
        if x % 2:
            x, op = 3*x + 1, "3x+1"
        else:
            x, op = x//2, "x/2"
        yield i, x, op
    if x != 1:
        raise ArithmeticError("Przekroczona granica dziewięciu bloków.")


def prefiksy():
    """Sprawdza wszystkie 16 382 niepuste ciągi bitów długości do 13."""
    yield ("dlugosc", "sprawdzono", "maksymalne_m", "slowo_z_maksimum")
    for k in range(1, 14):
        naj = -1
        for i in range(1 << k):
            w = format(i, f"0{k}b")
            n, m = start_z_potega(w)
            if parzystosci(n, k) != (w, 1 << m):
                raise ArithmeticError(w)
            if m > naj:
                naj, rekord = m, w
        yield k, 1 << k, naj, rekord


def podsumowanie():
    for s in ("AI", "IA", "XD", "ANIA", "47"):
        x = napis(s)
        n, wiersze = odczyt(x)
        print(f"{s!r}  n={n}  kod={x}  bloki={len(wiersze)}  kroki={zwykle_kroki(x, 1000)}")
    probki = list(pary())[1:]
    rozklad = Counter(w[-1] for w in probki)
    print(f"47 kroków wśród AA–ZZ  {rozklad[47]}/{len(probki)}")
    print(" ".join(w[0] for w in probki if w[-1] == 47))
    print("Liczba 47 bez kodowania", zwykle_kroki(47, 1000))
    print("Liczba 47 w kodzie czwórkowym", zwykle_kroki(kod(47), 1000))
    for s in ("AI", "ANIA"):
        w = "".join(format(x, "08b") for x in s.encode("utf-8"))
        n = najmniejszy_start(w)
        r, c = wspolczynniki(w)
        print(f"Parzystości {s}  k={len(w)}  r={r}  c={c}  min={n}  m={wykladnik(w)}")


if __name__ == "__main__":
    opcje = {"pary": pary, "podstawy": podstawy, "kroki": kroki, "prefiksy": prefiksy}
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tabela", nargs="?", choices=opcje)
    arg = parser.parse_args()
    if arg.tabela is None:
        podsumowanie()
    else:
        csv.writer(sys.stdout, lineterminator="\n").writerows(opcje[arg.tabela]())

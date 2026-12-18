#!/usr/bin/env python3
"""Sprawdzenie konstrukcji i przykładów. Python 3.9+ bez dodatkowych pakietów.

Uruchom: python3 collatz_kod.py
Funkcje do własnych prób: kod(47, 4), odczyt(158451029, 4), napis("AI").
Program nie czyta danych z plików, nie zapisuje ich i nie korzysta z sieci.
"""
from math import log2


def sprawdz(warunek, komunikat):
    if not warunek:
        raise AssertionError(komunikat)


def limit(b, maleje=False):
    """Minimalna górna granica liczby dzieleń przez dwa w jednym bloku."""
    if not isinstance(b, int) or b < 2:
        raise ValueError("Podstawa musi być liczbą całkowitą co najmniej 2.")
    return 3 * b + b % 2 + int(maleje)


def poprzednicy(y, granica, maleje=False):
    """Bez tabeli modulo 9. Sprawdza wprost równanie 3*x+1 = y*2**e."""
    if y < 1 or y % 2 == 0 or y % 3 == 0:
        raise ValueError("Stan musi być dodatni, nieparzysty i niepodzielny przez 3.")
    for e in range(1, granica + 1):
        x, reszta = divmod((y << e) - 1, 3)
        if reszta == 0 and x > 1 and x % 3 and (not maleje or x > y):
            yield e, x


def dopisz(y, cyfra, b=4, maleje=False):
    """W korzeniu cyfry zaczynają się od 1, w pozostałych węzłach od 0."""
    pierwsza = int(y == 1)
    if not pierwsza <= cyfra < b:
        raise ValueError("Niedozwolona cyfra lub zero wiodące.")
    for d, (e, x) in enumerate(poprzednicy(y, limit(b, maleje), maleje), pierwsza):
        if d == cyfra:
            return x
    raise AssertionError("Za mało poprzedników.")


def kod(n, b=4, maleje=False):
    """Zamienia liczbę n na nieparzysty kod E_b(n)."""
    limit(b, maleje)
    if not isinstance(n, int) or n < 0:
        raise ValueError("Oczekuję liczby całkowitej nieujemnej.")
    cyfry = []
    while n:
        n, d = divmod(n, b)
        cyfry.append(d)
    y = 1
    for d in reversed(cyfry):
        y = dopisz(y, d, b, maleje)
    return y


def blok(x):
    """Jeden krok nieparzysty oraz wszystkie bezpośrednio kolejne dzielenia."""
    if x < 1 or x % 2 == 0:
        raise ValueError("Oczekuję dodatniej liczby nieparzystej.")
    y = 3*x + 1
    e = 0
    while y % 2 == 0:
        y //= 2
        e += 1
    return y, e


def odczyt(x, b=4, maleje=False, max_cyfr=10000):
    """Odtwarza n i kolejne wiersze (x, cyfra, liczba dzieleń, y).

    Limit pozwala bezpiecznie odrzucić zbyt długie lub nieznane wejście.
    Do dekodowania używamy tablicy reszt zamiast funkcji poprzednicy.
    """
    granica = limit(b, maleje)
    wynik, pozycja = 0, 1
    wiersze = []
    while x != 1:
        if len(wiersze) >= max_cyfr:
            raise ValueError("Przekroczono limit długości odczytu.")
        y, e = blok(x)
        if x % 3 == 0 or e > granica or (maleje and x <= y):
            raise ValueError("Liczba poza kodem.")
        d = int(y == 1)
        for i in range(1 + int(maleje), e):
            if (y * pow(2, i, 9)) % 9 in (4, 7) and (y, i) != (1, 2):
                d += 1
        if d >= b:
            raise ValueError("Liczba poza kodem.")
        wiersze.append((x, d, e, y))
        wynik += d*pozycja
        pozycja *= b
        x = y
    return wynik, wiersze


def napis(tekst):
    """Każdy bajt UTF-8 zapisujemy czterema cyframi o podstawie 4.

    Cyfry dopisujemy w odwrotnej kolejności po znaczniku 1.
    Dzięki temu ostatnia usuwana cyfra jest znacznikiem końca.
    """
    cyfry = [(bajt >> s) & 3 for bajt in tekst.encode("utf-8")
             for s in (6, 4, 2, 0)]
    n = 1
    for d in reversed(cyfry):
        n = n*4 + d
    return kod(n)


def czytaj_napis(x, max_cyfr=10000):
    """Zwiększ max_cyfr, gdy napis przekracza 2499 bajtów UTF-8."""
    _, wiersze = odczyt(x, max_cyfr=max_cyfr)
    cyfry = [d for _, d, _, _ in wiersze]
    if not cyfry or cyfry.pop() != 1 or len(cyfry) % 4:
        raise ValueError("Brak znacznika lub niepełny bajt.")
    bajty = bytearray()
    for i in range(0, len(cyfry), 4):
        a, b, c, d = cyfry[i:i+4]
        bajty.append(64*a + 16*b + 4*c + d)
    return bajty.decode("utf-8")


def zwykle_kroki(x, maks):
    """Niezależna kontrola. Liczy zwykłe kroki do pierwszego wystąpienia 1."""
    for licznik in range(maks + 1):
        if x == 1:
            return licznik
        x = 3*x + 1 if x % 2 else x//2
    raise ValueError("Brak jedynki w podanym limicie.")


def sprawdz_granice(b, maleje):
    """Sprawdza osiągalność limitu i wymuszone rozgałęzienia poniżej limitu."""
    M = limit(b, maleje)
    for y in (1, 19, 11, 13, 5, 7, 17):  # korzeń oraz sześć reszt modulo 9
        lista = list(poprzednicy(y, M, maleje))
        sprawdz(len(lista) >= b - int(y == 1), (b, y, "górna granica"))
        for e, x in lista:
            sprawdz(3*x + 1 == y << e and x % 2 == 1, (y, e, x))

    def opcje(y):
        return {x for e, x in poprzednicy(y, M-1, maleje)}

    korzen, piec = opcje(1), opcje(5)
    sprawdz(len(piec) == b and 5 in korzen, (b, "węzeł 5"))
    if not maleje:
        wymuszony = 13 if b % 2 == 0 else 853
        sprawdz(len(korzen) == b-1 and wymuszony in piec, (b, "wymuszenie"))
        sprawdz(len(opcje(wymuszony)) == b-1, (b, "brak gałęzi"))
    else:
        sprawdz(len(korzen) == b-1 + b%2 and 53 in piec, (b, "wymuszenie"))
        sprawdz(len(opcje(53)) == b-1, (b, "brak gałęzi w 53"))
        if b % 2:
            sprawdz(341 in korzen and len(opcje(341)) == b-1, (b, "węzeł 341"))


def testy():
    for maleje in (False, True):
        for b in range(2, 257):
            sprawdz_granice(b, maleje)
        kody = [1]
        for n in range(1, 100001):
            q, d = divmod(n, 4)
            x = dopisz(kody[q], d, 4, maleje)
            y, e = blok(x)
            sprawdz(y == kody[q] and e <= limit(4, maleje), (n, x, y))
            sprawdz(not maleje or x > y, (n, "brak spadku"))
            kody.append(x)
        sprawdz(len(set(kody)) == len(kody), "Kolizja kodów.")
        for b in (2, 3, 4, 5, 10, 12, 15, 16, 60):
            for n in (*range(100), 2026, 2**64-1, 10**40+47):
                x = kod(n, b, maleje)
                wynik, wiersze = odczyt(x, b, maleje)
                sprawdz(n == wynik, (n, b, "odczyt"))
                suma = sum(e+1 for _, _, e, _ in wiersze)
                sprawdz(zwykle_kroki(x, suma) == suma, (n, b, "liczba kroków"))

    for s in ("", "AI", "ANIA", "Ania", "Żółć", "47", "SPINKA", "🧡", "A\0"):
        sprawdz(czytaj_napis(napis(s)) == s, ("tekst", s))
    sprawdz(kod(47) == 158451029 and zwykle_kroki(kod(47), 35) == 35, "47")
    sprawdz(napis("AI") == 13005589 and zwykle_kroki(napis("AI"), 47) == 47, "AI")
    sprawdz(napis("ANIA") == 531236098037573 and zwykle_kroki(napis("ANIA"), 93) == 93, "ANIA")
    # Oddzielny eksperyment z parzystością. T łączy 3x+1 z jednym dzieleniem.
    n, bity = 376223786, ""
    for _ in range(32):
        bity += str(n % 2)
        n = (3*n+1)//2 if n % 2 else n//2
    sprawdz(int(bity, 2).to_bytes(4, "big") == b"ANIA" and n == 15518, "parzystość")
    print("OK. Granice dla podstaw 2–256 i po 100 000 liczb dodatnich w obu wariantach podstawy 4.")


if __name__ == "__main__":
    testy()
    print("Podstawa   Dzieleń maks.   Kroki na bit   Przy wymaganym spadku")
    for b in (2, 3, 4, 5, 10, 12, 15, 16, 60):
        print(f"{b:8d} {limit(b):15d} {(limit(b)+1)/log2(b):14.4f} {(limit(b, True)+1)/log2(b):22.4f}")
    for etykieta, x in (("47", kod(47)), ("AI", napis("AI")), ("ANIA", napis("ANIA"))):
        _, dane = odczyt(x)
        print(f"{etykieta!r}  kod {x}  bloki {len(dane)}  zwykłe kroki {zwykle_kroki(x, 1000)}")
        print("Cyfry w kolejności odczytu", "".join(str(d) for _, d, _, _ in dane))

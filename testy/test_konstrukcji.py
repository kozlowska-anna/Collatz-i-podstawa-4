"""Kontrola danych, przypadków brzegowych oraz zgodności niezależnych obliczeń."""
import csv
from itertools import product
from pathlib import Path
import unittest

import collatz_kod as c
import eksperymenty as exp

DANE = Path(__file__).resolve().parents[1] / "dane"


class Konstrukcja(unittest.TestCase):
    def test_pierwsze_kody(self):
        self.assertEqual([c.kod(i) for i in range(8)],
                         [1, 5, 85, 341, 13, 53, 853, 3413])
        self.assertEqual(c.odczyt(158451029), (
            47, [(158451029, 3, 12, 116053), (116053, 3, 12, 85), (85, 2, 8, 1)]))
        self.assertEqual(c.kod(12), 227)
        self.assertEqual(c.kod(12, maleje=True), 3637)
        self.assertEqual(c.blok(227), (341, 1))

    def test_tablica_modulo_9(self):
        # Bez korzystania z funkcji poprzednicy ani ze wzoru na limit.
        oczekiwane = {1: [2, 4], 2: [1, 3], 4: [2, 6],
                      5: [3, 5], 7: [4, 6], 8: [1, 5]}
        for y, wykladniki in oczekiwane.items():
            w = [e for e in range(1, 7) if y*2**e % 9 in (4, 7)]
            self.assertEqual(w, wykladniki)

    def test_swiadek_dla_11(self):
        for y, oczekiwane in ((1, [5, 85, 341]), (5, [13, 53, 853, 3413]),
                              (13, [17, 277, 1109])):
            self.assertEqual([x for e, x in c.poprzednicy(y, 11)], oczekiwane)
        self.assertEqual(c.blok(17749), (13, 12))

    def test_kasowanie_i_odczyt(self):
        for b in range(2, 61):
            for maleje in (False, True):
                for n in (0, 1, 2, 47, b-1, b, b+1, b*b-1, b*b, 10**20+47):
                    x = c.kod(n, b, maleje)
                    m, bloki = c.odczyt(x, b, maleje)
                    self.assertEqual(m, n)
                    if n:
                        self.assertEqual(c.blok(x)[0], c.kod(n//b, b, maleje))
                    for we, d, e, wy in bloki:
                        self.assertEqual(we*3+1, wy << e)
                        self.assertTrue(0 <= d < b)
                        self.assertEqual(wy % 2, 1)
                        if maleje:
                            self.assertLess(wy, we)

    def test_odrzucenia(self):
        for x in (0, -1, 2, 3, 5461):
            with self.assertRaises(ValueError):
                c.odczyt(x)
        for args in ((1, 1), (-1, 4), (0, 0), (1, 3.5)):
            with self.assertRaises(ValueError):
                c.kod(*args)
        with self.assertRaises(ValueError):
            c.odczyt(c.kod(47), max_cyfr=2)
        with self.assertRaises(ValueError):
            c.odczyt(227, maleje=True)
        with self.assertRaises(ValueError):
            c.czytaj_napis(1)
        with self.assertRaises(ValueError):
            c.czytaj_napis(c.kod(2))
        with self.assertRaises(ValueError):
            c.czytaj_napis(c.kod(4))
        with self.assertRaises(UnicodeDecodeError):
            c.czytaj_napis(c.kod(int("13333", 4)))

    def test_rozne_znaczenia_47(self):
        oczekiwane = [(47, 104), (c.kod(47), 35), (c.napis("47"), 54),
                      (c.napis("AI"), 47), (c.kod(47, 12), 47), (c.kod(47, 15), 19)]
        for x, ile in oczekiwane:
            self.assertEqual(c.zwykle_kroki(x, ile), ile)
            with self.assertRaises(ValueError):
                c.zwykle_kroki(x, ile-1)


class Tekst(unittest.TestCase):
    def test_konwencje(self):
        for s, kroki in (("AI", 47), ("IA", 47), ("XD", 47), ("ANIA", 93),
                         ("Ai", 49), ("ai", 53), ("AI ", 61), ("AI\n", 76), ("VA", 50)):
            x = c.napis(s)
            self.assertEqual(c.czytaj_napis(x), s)
            self.assertEqual(c.zwykle_kroki(x, 1000), kroki)
        self.assertEqual(c.zwykle_kroki(c.kod(90433, 4, True), 1000), 54)

    def test_sufiksy_i_utf8(self):
        for u, v in product(("", "AN", "Żółć", "😅", "\0"), ("", "IA", "AI", "łąka", "\0")):
            x = c.napis(u+v)
            self.assertEqual(c.czytaj_napis(x), u+v)
            self.assertEqual(len(c.odczyt(x)[1]), 4*len((u+v).encode("utf-8"))+1)
            for _ in range(4*len(u.encode("utf-8"))):
                x = c.blok(x)[0]
            self.assertEqual(x, c.napis(v))

    def test_wszystkie_pary(self):
        rows = list(exp.pary())[1:]
        self.assertEqual(len(set(w[0] for w in rows)), 676)
        self.assertEqual(len(set(w[1] for w in rows)), 676)
        for s, x, bloki, dzielenia, zwykle in rows:
            self.assertEqual(c.czytaj_napis(x), s)
            self.assertEqual(bloki, 9)
            self.assertEqual(zwykle, bloki + dzielenia)
        self.assertEqual([w[0] for w in rows if w[-1] == 47],
                         "AI AV BG BT DD EH FD FP GA IA LE LP PC PQ PT PX QU QW RH RP RQ TE TG TY UP XD".split())


class Parzystosc(unittest.TestCase):
    def test_wszystkie_male_starty(self):
        for k in range(1, 11):
            slowa = set()
            for n in range(1, 2**k + 1):
                w, _ = exp.parzystosci(n, k)
                self.assertEqual(exp.najmniejszy_start(w), n)
                slowa.add(w)
            self.assertEqual(len(slowa), 2**k)

    def test_minimalnosc_przez_przeglad(self):
        # Niezależnie cofamy drogę od 1, 2, 4, 8... do pierwszego sukcesu.
        for k in range(1, 8):
            for bity in product("01", repeat=k):
                w = "".join(bity)
                for m in range(3**(k-1)+1):
                    x = 1 << m
                    for bit in reversed(w):
                        if bit == "0":
                            x *= 2
                        else:
                            x, reszta = divmod(2*x - 1, 3)
                            if reszta:
                                break
                    else:
                        self.assertEqual(exp.start_z_potega(w), (x, m))
                        break
                else:
                    self.fail(w)

    def test_wzory_i_ograniczenia(self):
        self.assertEqual(exp.start_z_potega("111"), (151, 9))
        self.assertEqual(exp.start_z_potega("0"*12), (4096, 0))
        self.assertEqual(exp.start_z_potega("10"), (1, 0))
        self.assertEqual(exp.wykladnik("1"*47), 3**46)
        with self.assertRaises(ValueError):
            exp.start_z_potega("1"*47)
        with self.assertRaises(ValueError):
            exp.wspolczynniki("102")

    def test_ania_i_ai(self):
        w = "".join(format(x, "08b") for x in b"ANIA")
        self.assertEqual(exp.parzystosci(376223786, 32), (w, 15518))
        self.assertEqual(exp.najmniejszy_start(w), 376223786)
        n, m = exp.start_z_potega(w)
        self.assertEqual(m, 72529)
        self.assertTrue(10**21837 <= n < 10**21838)
        self.assertEqual(exp.parzystosci(n, 32), (w, 1 << m))
        self.assertEqual(exp.start_z_potega("0100000101001001"), (8837162, 15))


class Tabele(unittest.TestCase):
    def test_zgodnosc_plikow(self):
        for fn in (exp.pary, exp.podstawy, exp.kroki, exp.prefiksy):
            with self.subTest(nazwa=fn.__name__):
                with (DANE / (fn.__name__ + ".csv")).open(encoding="utf-8", newline="") as plik:
                    self.assertEqual(list(csv.reader(plik)),
                                     [[str(w) for w in row] for row in fn()])

    def test_kroki(self):
        ruchy = list(exp.kroki())[1:]
        self.assertEqual(ruchy[0][1], 13005589)
        self.assertEqual(len(ruchy), 48)
        self.assertEqual(ruchy[-1][1], 1)
        for (_, x, _), (_, y, _) in zip(ruchy, ruchy[1:]):
            self.assertNotEqual(x, 1)
            self.assertEqual(y, x * 3 + 1 if x % 2 else x // 2)


if __name__ == "__main__":
    unittest.main()

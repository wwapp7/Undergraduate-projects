import random
import sys
import unittest
from pathlib import Path

import pandas as pd

KATALOG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KATALOG / "algorytmy"))

import tabu
import wspinaczka
import wyzarzanie
from trasy_startowe import TRASY_STARTOWE

MODULY = [tabu, wspinaczka, wyzarzanie]


def plik(n):
    return KATALOG / "data" / f"Dane_TSP_{n}.xlsx"


class TestDanych(unittest.TestCase):
    def test_macierz_zgodna_z_pandas(self):
        for n in (48, 76):
            ramka = pd.read_excel(plik(n), header=0, index_col=0)
            ramka.index = ramka.index.astype(int)
            ramka.columns = ramka.columns.astype(int)
            rng = random.Random(n)
            for modul in MODULY:
                dane = modul.wczytaj_dane(plik(n))
                self.assertEqual(len(dane), n)
                for _ in range(500):
                    a, b = rng.sample(range(1, n + 1), 2)
                    self.assertEqual(dane[a][b], ramka[a][b])


class TestTrasStartowych(unittest.TestCase):
    def test_dlugosci(self):
        oczekiwane = {
            (48, "kolejnosc"): 49840, (48, "lista"): 29212, (48, "tabu"): 15637,
            (76, "kolejnosc"): 150779.86312261975, (76, "solver"): 112630.79793094026,
            (76, "srednia"): 176331.36676323233, (127, "kolejnosc"): 393998.2758872465,
        }
        for (n, nazwa), dlugosc in oczekiwane.items():
            trasa = TRASY_STARTOWE[n][nazwa]
            self.assertEqual(sorted(trasa), list(range(1, n + 1)))
            self.assertAlmostEqual(tabu.oblicz_odleglosc(tabu.wczytaj_dane(plik(n)), trasa), dlugosc, places=6)


class TestTabu(unittest.TestCase):
    def test_wynik_pierwotnego_eksperymentu(self):
        dane = tabu.wczytaj_dane(plik(48))
        odleglosc, trasa, _ = tabu.tabu(dane, TRASY_STARTOWE[48]["kolejnosc"], "invert", "liczba iteracji", 100, 10)
        self.assertEqual(odleglosc, 10917)
        self.assertEqual(trasa[:6], [1, 9, 40, 15, 46, 33])


class TestPowtarzalnosci(unittest.TestCase):
    def test_to_samo_ziarno_ten_sam_wynik(self):
        dane = wyzarzanie.wczytaj_dane(plik(48))
        wyniki = []
        for _ in range(2):
            random.seed(123)
            wyniki.append(wyzarzanie.symulowane_wyzarzanie(dane, TRASY_STARTOWE[48]["lista"], 1000, 0.9, 10 ** 9,
                                                           "invert", 100)[:2])
        self.assertEqual(wyniki[0], wyniki[1])


if __name__ == "__main__":
    unittest.main()

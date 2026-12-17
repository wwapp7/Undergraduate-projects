import random
import sys
import unittest
from pathlib import Path

import numpy as np

KATALOG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(KATALOG / "algorytmy"))

import genetyczny
import genetyczny_z_modyfikacjami

MODULY = [genetyczny, genetyczny_z_modyfikacjami]


def dlugosc_wzorcowa(trasa, dane):
    return sum(dane[trasa[i]][trasa[(i + 1) % len(trasa)]] for i in range(len(trasa)))


def pmx_wzorcowy(parent1, parent2):
    size = len(parent1)
    a, b = sorted(random.sample(range(size), 2))
    child1 = [None] * size
    child2 = [None] * size
    child1[a:b+1] = parent1[a:b+1]
    child2[a:b+1] = parent2[a:b+1]
    for i in range(size):
        if parent2[i] not in child1:
            for j in range(size):
                if child1[j] is None:
                    child1[j] = parent2[i]
                    break
        if parent1[i] not in child2:
            for j in range(size):
                if child2[j] is None:
                    child2[j] = parent1[i]
                    break
    return child1, child2


def ox_wzorcowy(parent1, parent2):
    size = len(parent1)
    a, b = sorted(random.sample(range(size), 2))
    child1 = [None] * size
    child2 = [None] * size
    child1[a:b+1] = parent1[a:b+1]
    child2[a:b+1] = parent2[a:b+1]

    def fill_child(child, parent):
        current_pos = (b + 1) % size
        for gene in parent:
            if gene not in child:
                child[current_pos] = gene
                current_pos = (current_pos + 1) % size

    fill_child(child1, parent2)
    fill_child(child2, parent1)
    return child1, child2


def pmx_z_mapowaniem_wzorcowy(parent1, parent2):
    size = len(parent1)
    a, b = sorted(random.sample(range(size), 2))
    while parent1[(b + 1) % size] != parent2[(b + 1) % size]:
        parent1 = parent1[1:] + parent1[:1]
    child1 = [None] * size
    child2 = [None] * size
    child1[a:b + 1] = parent1[a:b + 1]
    child2[a:b + 1] = parent2[a:b + 1]
    for i in range(size):
        if i < a or i > b:
            gene = parent2[i]
            while gene in child1:
                gene = parent2[parent1.index(gene)]
            child1[i] = gene
    for i in range(size):
        if i < a or i > b:
            gene = parent1[i]
            while gene in child2:
                gene = parent1[parent2.index(gene)]
            child2[i] = gene
    return child1, child2


def ruletka_wzorcowa(populacja, oceny, przesuniecie):
    odwrocone_oceny = [1 / (ocena + przesuniecie) for ocena in oceny]
    suma_ocen = sum(odwrocone_oceny)
    prawdopodobienstwa = [ocena / suma_ocen for ocena in odwrocone_oceny]
    indeks = np.random.choice(range(len(populacja)), p=prawdopodobienstwa)
    return populacja[indeks]


class TestDlugosciTrasy(unittest.TestCase):
    def setUp(self):
        self.kwadrat = np.array([
            [0, 1, 2, 1],
            [1, 0, 1, 2],
            [2, 1, 0, 1],
            [1, 2, 1, 0],
        ], dtype=float)
        self.att48 = genetyczny.wczytaj_dane(KATALOG / "data" / "Dane_TSP_48.xlsx")

    def test_kwadrat_kazda_krawedz_raz(self):
        for modul in MODULY:
            self.assertEqual(modul.oblicz_dlugosc_trasy([0, 1, 2, 3], self.kwadrat), 4)
            self.assertEqual(modul.oblicz_dlugosc_trasy([0, 2, 1, 3], self.kwadrat), 6)

    def test_niezaleznosc_od_punktu_startowego_i_kierunku(self):
        trasa = list(np.random.default_rng(1).permutation(48))
        for modul in MODULY:
            wzorzec = modul.oblicz_dlugosc_trasy(trasa, self.att48)
            self.assertEqual(modul.oblicz_dlugosc_trasy(trasa[17:] + trasa[:17], self.att48), wzorzec)
            self.assertEqual(modul.oblicz_dlugosc_trasy(trasa[::-1], self.att48), wzorzec)

    def test_zgodnosc_z_definicja(self):
        rng = np.random.default_rng(2)
        for _ in range(50):
            trasa = list(rng.permutation(48))
            for modul in MODULY:
                self.assertEqual(modul.oblicz_dlugosc_trasy(trasa, self.att48), dlugosc_wzorcowa(trasa, self.att48))

    def test_optimum_att48(self):
        self.assertGreaterEqual(min(genetyczny.oblicz_dlugosc_trasy(list(np.random.default_rng(s).permutation(48)), self.att48)
                                    for s in range(20)), 10628)


class TestOperatorow(unittest.TestCase):
    def porownaj(self, szybki, wzorcowy, n=127, proby=300):
        rng = np.random.default_rng(3)
        for proba in range(proby):
            p1 = list(rng.permutation(n))
            p2 = list(rng.permutation(n))
            random.seed(proba)
            wynik = szybki(list(p1), list(p2))
            random.seed(proba)
            wzorzec = wzorcowy(list(p1), list(p2))
            self.assertEqual(wynik, wzorzec)
            for dziecko in wynik:
                self.assertEqual(sorted(dziecko), list(range(n)))

    def test_pmx_podstawowy(self):
        self.porownaj(genetyczny.krzyzowanie_pmx, pmx_wzorcowy)

    def test_ox_podstawowy(self):
        self.porownaj(genetyczny.krzyzowanie_ox, ox_wzorcowy)

    def test_pmx_z_modyfikacjami(self):
        self.porownaj(genetyczny_z_modyfikacjami.krzyzowanie_pmx, pmx_z_mapowaniem_wzorcowy)

    def test_ox_z_modyfikacjami(self):
        self.porownaj(genetyczny_z_modyfikacjami.krzyzowanie_ox, ox_wzorcowy)

    def test_ruletka(self):
        rng = np.random.default_rng(4)
        for modul, przesuniecie in [(genetyczny, 1e-6), (genetyczny_z_modyfikacjami, 0)]:
            populacja = [list(rng.permutation(10)) for _ in range(50)]
            oceny = list(rng.uniform(1000, 2000, 50))
            np.random.seed(5)
            wynik = [modul.selekcja_ruletkowa(populacja, oceny) for _ in range(200)]
            np.random.seed(5)
            wzorzec = [ruletka_wzorcowa(populacja, oceny, przesuniecie) for _ in range(200)]
            self.assertEqual(wynik, wzorzec)


if __name__ == "__main__":
    unittest.main()

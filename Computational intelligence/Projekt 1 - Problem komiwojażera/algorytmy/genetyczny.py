import numpy as np
import pandas as pd
import random
import time
from openpyxl import load_workbook


def wczytaj_dane(plik):
    dane = pd.read_excel(plik, index_col=0, header=0)
    return np.array(dane)


def oblicz_dlugosc_trasy(kombinacja, dane):
    return sum(dane[kombinacja[i - 1], kombinacja[i]] for i in range(len(kombinacja))) + dane[kombinacja[-1], kombinacja[0]]


def selekcja_turniejowa(populacja, oceny, wielkosc_turnieju=3):
    uczestnicy = random.sample(range(len(populacja)), wielkosc_turnieju)
    najlepszy = min(uczestnicy, key=lambda idx: oceny[idx])
    return populacja[najlepszy]


def selekcja_ruletkowa(populacja, oceny):
    odwrocone_oceny = [1 / (ocena + 1e-6) for ocena in oceny]
    suma_ocen = sum(odwrocone_oceny)
    prawdopodobienstwa = [ocena / suma_ocen for ocena in odwrocone_oceny]
    indeks = np.random.choice(range(len(populacja)), p=prawdopodobienstwa)
    return populacja[indeks]


def krzyzowanie_pmx(parent1, parent2):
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


def krzyzowanie_ox(parent1, parent2):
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


def mutacja(indywidual, prawdopodobienstwo_mutacji):
    if random.random() < prawdopodobienstwo_mutacji:
        i, j = random.sample(range(len(indywidual)), 2)
        indywidual[i], indywidual[j] = indywidual[j], indywidual[i]
    return indywidual



def algorytm_genetyczny(dane, wielkosc_populacji, prawdopodobienstwo_mutacji, liczba_generacji, metoda_selekcji, metoda_krzyzowania):
    start_time = time.time()

    populacja = [list(np.random.permutation(len(dane))) for _ in range(wielkosc_populacji)]
    najlepsza_odleglosc = float('inf')
    najlepsza_kombinacja = []

    for generacja in range(liczba_generacji):
        
        oceny = [oblicz_dlugosc_trasy(indywidual, dane) for indywidual in populacja]
        najlepszy_idx = np.argmin(oceny)

        if oceny[najlepszy_idx] < najlepsza_odleglosc:
            najlepsza_odleglosc = oceny[najlepszy_idx]
            najlepsza_kombinacja = populacja[najlepszy_idx]

        if generacja % (liczba_generacji // 10) == 0 or generacja == liczba_generacji - 1:
            print(f"Generacja {generacja + 1}/{liczba_generacji}: Najlepsza odległość = {najlepsza_odleglosc}")

        rodzice = [metoda_selekcji(populacja, oceny) for _ in range(wielkosc_populacji)]

        dzieci = []
        for i in range(0, wielkosc_populacji, 2):
            dziecko1, dziecko2 = metoda_krzyzowania(rodzice[i], rodzice[i+1])
            dzieci.extend([dziecko1, dziecko2])

        populacja = [mutacja(indywidual, prawdopodobienstwo_mutacji) for indywidual in dzieci]

    czas = time.time() - start_time
    return najlepsza_odleglosc, najlepsza_kombinacja, czas


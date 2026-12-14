import numpy as np
import pandas as pd
import random
import time


def wczytaj_dane(plik):
    dane = pd.read_excel(plik, index_col=0, header=0)
    return np.nan_to_num(np.array(dane, dtype=float)).tolist()


def oblicz_dlugosc_trasy(kombinacja, dane):
    return sum(dane[kombinacja[i - 1]][kombinacja[i]] for i in range(len(kombinacja)))


def selekcja_turniejowa(populacja, oceny, wielkosc_turnieju=3):
    uczestnicy = random.sample(range(len(populacja)), wielkosc_turnieju)
    najlepszy = min(uczestnicy, key=lambda idx: oceny[idx])
    return populacja[najlepszy]


def selekcja_ruletkowa(populacja, oceny):
    odwrocone_oceny = [1 / ocena for ocena in oceny]
    suma_ocen = sum(odwrocone_oceny)
    prawdopodobienstwa = [ocena / suma_ocen for ocena in odwrocone_oceny]
    indeks = np.random.choice(range(len(populacja)), p=prawdopodobienstwa)
    return populacja[indeks]


def synchronizuj_miasta(p1, p2, b):
    size = len(p1)
    while p1[(b + 1) % size] != p2[(b + 1) % size]:
        p1 = p1[1:] + p1[:1]
    return p1


def krzyzowanie_pmx(parent1, parent2, synchronizacja=False):
    size = len(parent1)
    a, b = sorted(random.sample(range(size), 2))

    if synchronizacja:
        parent1 = synchronizuj_miasta(parent1, parent2, b)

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


def krzyzowanie_ox(parent1, parent2, synchronizacja=False):
    size = len(parent1)
    a, b = sorted(random.sample(range(size), 2))

    if synchronizacja:
        parent1 = synchronizuj_miasta(parent1, parent2, b)

    child1 = [None] * size
    child2 = [None] * size

    child1[a:b + 1] = parent1[a:b + 1]
    child2[a:b + 1] = parent2[a:b + 1]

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


def algorytm_genetyczny(dane, wielkosc_populacji, prawdopodobienstwo_mutacji, liczba_generacji, metoda_selekcji,
                        metoda_krzyzowania, odwracanie=False, synchronizacja=False, powtarzanie=False,
                        max_iteracji=5):
    start_time = time.time()

    populacja = [[int(x) for x in np.random.permutation(len(dane))] for _ in range(wielkosc_populacji)]
    najlepsza_odleglosc = float('inf')
    najlepsza_kombinacja = []
    limit = max_iteracji if powtarzanie else 1

    for generacja in range(liczba_generacji):

        oceny = [oblicz_dlugosc_trasy(indywidual, dane) for indywidual in populacja]
        najlepszy_idx = int(np.argmin(oceny))

        if oceny[najlepszy_idx] < najlepsza_odleglosc:
            najlepsza_odleglosc = oceny[najlepszy_idx]
            najlepsza_kombinacja = list(populacja[najlepszy_idx])

        rodzice = [metoda_selekcji(populacja, oceny) for _ in range(wielkosc_populacji)]

        dzieci = []
        for i in range(0, wielkosc_populacji, 2):
            parent1 = rodzice[i]
            parent2 = rodzice[i + 1]

            if odwracanie:
                if random.random() < 0.5:
                    parent1 = parent1[::-1]
                if random.random() < 0.5:
                    parent2 = parent2[::-1]

            najlepsze_dzieci = []
            najlepszy_rodzic = min(oblicz_dlugosc_trasy(parent1, dane), oblicz_dlugosc_trasy(parent2, dane))
            iteracje = 0

            while iteracje < limit:
                dziecko1, dziecko2 = metoda_krzyzowania(parent1, parent2, synchronizacja)
                ocena1 = oblicz_dlugosc_trasy(dziecko1, dane)
                ocena2 = oblicz_dlugosc_trasy(dziecko2, dane)

                najlepsze_dzieci.append((dziecko1, ocena1))
                najlepsze_dzieci.append((dziecko2, ocena2))

                if min(ocena1, ocena2) < najlepszy_rodzic:
                    break

                iteracje += 1

            najlepsze_dzieci.sort(key=lambda x: x[1])
            dzieci.extend([najlepsze_dzieci[0][0], najlepsze_dzieci[1][0]])

        populacja = [mutacja(indywidual, prawdopodobienstwo_mutacji) for indywidual in dzieci]

    oceny = [oblicz_dlugosc_trasy(indywidual, dane) for indywidual in populacja]
    najlepszy_idx = int(np.argmin(oceny))
    if oceny[najlepszy_idx] < najlepsza_odleglosc:
        najlepsza_odleglosc = oceny[najlepszy_idx]
        najlepsza_kombinacja = list(populacja[najlepszy_idx])

    czas = time.time() - start_time
    return najlepsza_odleglosc, najlepsza_kombinacja, czas

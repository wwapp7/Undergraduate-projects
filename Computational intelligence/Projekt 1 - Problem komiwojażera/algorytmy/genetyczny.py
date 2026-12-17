import numpy as np
import pandas as pd
import random
import time


def wczytaj_dane(plik):
    dane = pd.read_excel(plik, index_col=0, header=0)
    return np.array(dane)


def oblicz_dlugosc_trasy(kombinacja, dane):
    trasa = np.asarray(kombinacja)
    return sum(dane[np.roll(trasa, 1), trasa].tolist())


def selekcja_turniejowa(populacja, oceny, wielkosc_turnieju=3):
    uczestnicy = random.sample(range(len(populacja)), wielkosc_turnieju)
    najlepszy = min(uczestnicy, key=lambda idx: oceny[idx])
    return populacja[najlepszy]


_ruletka = {"oceny": None, "prawdopodobienstwa": None}


def selekcja_ruletkowa(populacja, oceny):
    if _ruletka["oceny"] is not oceny:
        odwrocone_oceny = [1 / (ocena + 1e-6) for ocena in oceny]
        suma_ocen = sum(odwrocone_oceny)
        _ruletka["oceny"] = oceny
        _ruletka["prawdopodobienstwa"] = [ocena / suma_ocen for ocena in odwrocone_oceny]
    indeks = np.random.choice(range(len(populacja)), p=_ruletka["prawdopodobienstwa"])
    return populacja[indeks]


def krzyzowanie_pmx(parent1, parent2):
    size = len(parent1)
    a, b = sorted(random.sample(range(size), 2))

    def utworz_dziecko(srodek, dawca):
        dziecko = [None] * size
        dziecko[a:b + 1] = srodek[a:b + 1]
        obecne = set(dziecko[a:b + 1])
        wolne = [j for j in range(size) if j < a or j > b]
        k = 0
        for gen in dawca:
            if gen not in obecne:
                dziecko[wolne[k]] = gen
                obecne.add(gen)
                k += 1
        return dziecko

    return utworz_dziecko(parent1, parent2), utworz_dziecko(parent2, parent1)


def krzyzowanie_ox(parent1, parent2):
    size = len(parent1)
    a, b = sorted(random.sample(range(size), 2))

    def utworz_dziecko(srodek, dawca):
        dziecko = [None] * size
        dziecko[a:b + 1] = srodek[a:b + 1]
        obecne = set(dziecko[a:b + 1])
        pozycja = (b + 1) % size
        for gen in dawca:
            if gen not in obecne:
                dziecko[pozycja] = gen
                obecne.add(gen)
                pozycja = (pozycja + 1) % size
        return dziecko

    return utworz_dziecko(parent1, parent2), utworz_dziecko(parent2, parent1)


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

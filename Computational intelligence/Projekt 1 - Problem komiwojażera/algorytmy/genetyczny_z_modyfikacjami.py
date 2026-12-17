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
        odwrocone_oceny = [1 / ocena for ocena in oceny]
        suma_ocen = sum(odwrocone_oceny)
        _ruletka["oceny"] = oceny
        _ruletka["prawdopodobienstwa"] = [ocena / suma_ocen for ocena in odwrocone_oceny]
    indeks = np.random.choice(range(len(populacja)), p=_ruletka["prawdopodobienstwa"])
    return populacja[indeks]


def krzyzowanie_pmx(parent1, parent2):
    size = len(parent1)
    a, b = sorted(random.sample(range(size), 2))

    def synchronizuj_miasta(p1, p2, b):
        przesuniecie = (p1.index(p2[(b + 1) % size]) - (b + 1)) % size
        if przesuniecie == 0:
            return p1
        return p1[przesuniecie:] + p1[:przesuniecie]

    parent1 = synchronizuj_miasta(parent1, parent2, b)

    def utworz_dziecko(srodek, dawca):
        dziecko = [None] * size
        dziecko[a:b + 1] = srodek[a:b + 1]
        obecne = set(dziecko[a:b + 1])
        pozycje = {gen: i for i, gen in enumerate(srodek)}
        for i in range(size):
            if i < a or i > b:
                gene = dawca[i]
                while gene in obecne:
                    gene = dawca[pozycje[gene]]
                dziecko[i] = gene
                obecne.add(gene)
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


def algorytm_genetyczny(dane, wielkosc_populacji, prawdopodobienstwo_mutacji, liczba_generacji, metoda_selekcji,
                        metoda_krzyzowania, max_iteracji):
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

        rodzice = [metoda_selekcji(populacja, oceny) for _ in range(wielkosc_populacji)]

        dzieci = []
        for i in range(0, wielkosc_populacji, 2):
            parent1 = rodzice[i]
            parent2 = rodzice[i + 1]

            if random.random() < 0.5:
                parent1 = parent1[::-1]
            if random.random() < 0.5:
                parent2 = parent2[::-1]

            najlepsze_dzieci = []
            najlepszy_rodzic = min(oblicz_dlugosc_trasy(parent1, dane), oblicz_dlugosc_trasy(parent2, dane))
            iteracje = 0

            while iteracje < max_iteracji:
                dziecko1, dziecko2 = metoda_krzyzowania(parent1, parent2)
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

    czas = time.time() - start_time
    return najlepsza_odleglosc, najlepsza_kombinacja, czas

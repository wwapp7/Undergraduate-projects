import numpy as np
import pandas as pd
import random
import time

def wczytaj_dane(plik):
    dane = pd.read_excel(plik, index_col=0, header=0)
    return np.array(dane)


def oblicz_dlugosc_trasy(kombinacja, dane):
    return sum(dane[kombinacja[i - 1], kombinacja[i]] for i in range(len(kombinacja))) + dane[
        kombinacja[-1], kombinacja[0]]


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


def krzyzowanie_pmx(parent1, parent2):
    size = len(parent1)
    a, b = sorted(random.sample(range(size), 2))

    def synchronizuj_miasta(p1, p2, b):
        while p1[(b + 1) % size] != p2[(b + 1) % size]:
            p1 = p1[1:] + p1[:1]
        return p1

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

        print(f"Generacja {generacja + 1}/{liczba_generacji}: Najlepsza odległość = {najlepsza_odleglosc}")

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


if __name__ == "__main__":
    dane = wczytaj_dane("../data/Dane_TSP_48.xlsx")

    wielkosci_populacji = [50, 100, 500, 1000]
    prawdopodobienstwa_mutacji = [0.05, 0.1, 0.2, 0.5]
    liczby_generacji = [200, 500, 1000, 2000]
    metody_selekcji = [selekcja_turniejowa, selekcja_ruletkowa]
    metody_krzyzowania = [krzyzowanie_pmx, krzyzowanie_ox]
    max_iteracji = 10

    wyniki = []

    for powtorzenie in range(3):
        for wielkosc_populacji in wielkosci_populacji:
            for prawdopodobienstwo_mutacji in prawdopodobienstwa_mutacji:
                for liczba_generacji in liczby_generacji:
                    for metoda_selekcji in metody_selekcji:
                        for metoda_krzyzowania in metody_krzyzowania:
                            najlepsza_odleglosc, najlepsza_kombinacja, czas = algorytm_genetyczny(
                                dane,
                                wielkosc_populacji,
                                prawdopodobienstwo_mutacji,
                                liczba_generacji,
                                metoda_selekcji,
                                metoda_krzyzowania,
                                max_iteracji
                            )

                            wyniki.append([
                                powtorzenie + 1,
                                wielkosc_populacji,
                                prawdopodobienstwo_mutacji,
                                liczba_generacji,
                                metoda_selekcji.__name__,
                                metoda_krzyzowania.__name__,
                                najlepsza_odleglosc,
                                czas
                            ])

    kolumny = ["Powtórzenie", "Populacja", "Mutacja", "Generacje", "Selekcja", "Krzyżowanie", "Najlepsza Odległość", "Czas"]
    df_wyniki = pd.DataFrame(wyniki, columns=kolumny)
    df_wyniki.to_excel("wyniki_TSP.xlsx", index=False)

    print("Eksperymenty zakończone, wyniki zapisane do wyniki_TSP.xlsx")

import random
import time
from itertools import accumulate

import numpy as np
import pandas as pd


def wczytaj_dane(plik):
    dane = pd.read_excel(plik, header=0, index_col=0)
    return np.nan_to_num(dane.to_numpy(dtype=float))


def oblicz_odleglosc(odleglosci, sciezka):
    sciezka = np.asarray(sciezka)
    return float(odleglosci[sciezka, np.roll(sciezka, -1)].sum())


def zaktualizuj_feromon(feromon, sciezki, odleglosci, rho, Q):
    feromon *= (1 - rho)
    sciezki = np.asarray(sciezki)
    miasta1 = sciezki.ravel()
    miasta2 = np.roll(sciezki, -1, axis=1).ravel()
    delta = np.repeat(Q / np.asarray(odleglosci), sciezki.shape[1])
    np.add.at(feromon, (miasta1, miasta2), delta)
    np.add.at(feromon, (miasta2, miasta1), delta)


def zbuduj_sciezke(wagi, liczba_miast):
    aktualne_miasto = random.randrange(liczba_miast)
    nieodwiedzone = list(range(liczba_miast))
    nieodwiedzone.remove(aktualne_miasto)
    sciezka = [aktualne_miasto]

    while nieodwiedzone:
        wiersz = wagi[aktualne_miasto]
        skumulowane = list(accumulate(wiersz[j] for j in nieodwiedzone))
        if skumulowane[-1] <= 0:
            wybrane_miasto = random.choice(nieodwiedzone)
        else:
            wybrane_miasto = random.choices(nieodwiedzone, cum_weights=skumulowane)[0]
        sciezka.append(wybrane_miasto)
        nieodwiedzone.remove(wybrane_miasto)
        aktualne_miasto = wybrane_miasto

    return sciezka


def algorytm_mrowkowy(odleglosci, liczba_mrowek, liczba_iteracji, rho, Q=1.0):
    start = time.time()

    liczba_miast = len(odleglosci)
    with np.errstate(divide="ignore"):
        eta = np.where(odleglosci > 0, 1 / odleglosci, 0.0)
    feromon = np.ones((liczba_miast, liczba_miast))
    najlepsza_odleglosc = float("inf")
    najlepsza_sciezka = []

    for iteracja in range(liczba_iteracji):
        wagi = (feromon * eta).tolist()
        sciezki = [zbuduj_sciezke(wagi, liczba_miast) for _ in range(liczba_mrowek)]
        tablica = np.asarray(sciezki)
        dlugosci = odleglosci[tablica, np.roll(tablica, -1, axis=1)].sum(axis=1)

        najlepsza = int(np.argmin(dlugosci))
        if dlugosci[najlepsza] < najlepsza_odleglosc:
            najlepsza_odleglosc = float(dlugosci[najlepsza])
            najlepsza_sciezka = [miasto + 1 for miasto in sciezki[najlepsza]]

        zaktualizuj_feromon(feromon, tablica, dlugosci, rho, Q)

    koniec = time.time()
    return najlepsza_odleglosc, najlepsza_sciezka, round((koniec - start), 4)

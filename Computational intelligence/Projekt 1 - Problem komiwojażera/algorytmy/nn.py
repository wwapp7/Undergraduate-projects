import time
import pandas as pd


def wczytaj_dane(plik):
    dane = pd.read_excel(plik, header=0, index_col=0)

    dane.index = dane.index.astype(int)
    dane.columns = dane.columns.astype(int)

    return dane


def nn(lista_miast, miasto_startowe):
    start = time.time()
    odleglosci_od_startowego_miasta = lista_miast[miasto_startowe]
    kombinacja = [miasto_startowe]
    dystans = 0
    n = len(lista_miast)

    while len(kombinacja) < n:
        aktualne_miasto = kombinacja[-1]
        dystans += lista_miast[aktualne_miasto][lista_miast[aktualne_miasto] != 0].min()
        kombinacja.append(lista_miast[aktualne_miasto][lista_miast[aktualne_miasto] != 0].idxmin())
        lista_miast = lista_miast.drop(columns=aktualne_miasto)
        lista_miast = lista_miast.drop(index=aktualne_miasto)
    koniec = time.time()

    return dystans + odleglosci_od_startowego_miasta[kombinacja[-1]], (koniec - start) / 60, kombinacja
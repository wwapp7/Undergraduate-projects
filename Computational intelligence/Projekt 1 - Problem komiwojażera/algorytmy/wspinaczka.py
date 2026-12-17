import time
import pandas as pd
import random


def wczytaj_dane(plik):
    dane = pd.read_excel(plik, header=0, index_col=0)
    dane.index = dane.index.astype(int)
    dane.columns = dane.columns.astype(int)
    return {m1: [None] + [dane.at[m2, m1].item() for m2 in range(1, len(dane) + 1)] for m1 in dane.columns}


def oblicz_odleglosc(lista_miast, kombinacja):
    odleglosc = 0
    for i in range(len(kombinacja) - 1):
        miasto1 = kombinacja[i]
        miasto2 = kombinacja[i + 1]
        odleglosc += lista_miast[miasto1][miasto2]
    return odleglosc + lista_miast[kombinacja[0]][kombinacja[-1]]
def ruch(kombinacja, typ, i, j):

    match typ:

        case "swap":
            nowa_kombinacja = kombinacja[:]
            nowa_kombinacja[i], nowa_kombinacja[j] = nowa_kombinacja[j], nowa_kombinacja[i]
            return nowa_kombinacja

        case "insert":
            nowa_kombinacja = kombinacja[:]
            miasto = nowa_kombinacja.pop(i)
            nowa_kombinacja.insert(j, miasto)
            return nowa_kombinacja

        case "invert":
            nowa_kombinacja = kombinacja[:]
            if i > j:
                i, j = j, i
            nowa_kombinacja[i:j + 1] = nowa_kombinacja[i:j + 1][::-1]
            return nowa_kombinacja

        case _:
            print("Zły typ ruchu")
            return None
        
def wspinaczka(lista_miast, kombinacja, max_iter, typ_ruchu):

    licznik = 0
    n = len(kombinacja)
    najlepsza_kombinacja = kombinacja[:]
    najlepsza_odleglosc = oblicz_odleglosc(lista_miast, kombinacja)

    while licznik <= max_iter:
        i, j = random.sample(range(n), 2)
        nowa_kombinacja = ruch(najlepsza_kombinacja, typ_ruchu, i, j)
        nowa_odleglosc = oblicz_odleglosc(lista_miast, nowa_kombinacja)

        if nowa_odleglosc < najlepsza_odleglosc:
            najlepsza_odleglosc = nowa_odleglosc
            najlepsza_kombinacja = nowa_kombinacja
        licznik += 1


    return najlepsza_kombinacja, najlepsza_odleglosc

def wspinaczka_z_multistartem(lista_miast, typ_ruchu, liczba_startow, max_iter):
    najlepsza_kombinacja = None
    najlepsza_odleglosc = float('inf')

    start_time = time.time()

    for _ in range(liczba_startow):
        vector = list(range(1, len(lista_miast) + 1))
        random.shuffle(vector)
        kombinacja_poczatkowa = vector
        wynik = wspinaczka(lista_miast, kombinacja_poczatkowa, max_iter, typ_ruchu)

        if wynik[1] < najlepsza_odleglosc:
            najlepsza_kombinacja, najlepsza_odleglosc = wynik

    end_time = time.time()
    czas_wykonania = end_time - start_time

    return najlepsza_kombinacja, najlepsza_odleglosc, czas_wykonania


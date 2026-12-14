import math
import time
import random
import pandas as pd

def wczytaj_dane(plik):
    dane = pd.read_excel(plik, header=0, index_col=0)

    dane.index = dane.index.astype(int)
    dane.columns = dane.columns.astype(int)

    return dane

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
            indeks1 = nowa_kombinacja.index(i)
            indeks2 = nowa_kombinacja.index(j)
            nowa_kombinacja[indeks1], nowa_kombinacja[indeks2] = nowa_kombinacja[indeks2], nowa_kombinacja[indeks1]
            return nowa_kombinacja

        case "insert":
            nowa_kombinacja = kombinacja[:]
            nowa_kombinacja.remove(i)
            nowa_kombinacja.insert(j, i)
            return nowa_kombinacja

        case "invert":
            nowa_kombinacja = kombinacja[:]
            indeks1 = nowa_kombinacja.index(i)
            indeks2 = nowa_kombinacja.index(j)
            if indeks1 > indeks2:
                indeks1, indeks2 = indeks2, indeks1
            nowa_kombinacja[indeks1:indeks2 + 1] = reversed(nowa_kombinacja[indeks1:indeks2 + 1])
            return nowa_kombinacja

        case _:
            print("Zły typ ruchu")
            return None

def symulowane_wyzarzanie(lista_miast, kombinacja_poczatkowa, temperatura_poczatkowa, tempo_chlodzenia, liczba_iteracji,
                          typ_ruchu, liczba_sasiadow):
    start = time.time()

    najlepsza_kombinacja = kombinacja_poczatkowa[:]
    najlepsza_odleglosc = oblicz_odleglosc(lista_miast, najlepsza_kombinacja)
    aktualna_odleglosc = oblicz_odleglosc(lista_miast, kombinacja_poczatkowa)
    aktualna_kombinacja = kombinacja_poczatkowa[:]

    temperatura = temperatura_poczatkowa

    for iteracja in range(liczba_iteracji):
        print(f"Iteracja {iteracja}:")
        for _ in range(liczba_sasiadow):
            i, j = random.sample(range(1, len(lista_miast) + 1), 2)
            nowa_kombinacja = ruch(aktualna_kombinacja, typ_ruchu, i, j)
            nowa_odleglosc = oblicz_odleglosc(lista_miast, nowa_kombinacja)
            delta = nowa_odleglosc - aktualna_odleglosc


            if delta < 0 or random.random() < math.exp(-delta / temperatura):
                    aktualna_kombinacja = nowa_kombinacja[:]
                    aktualna_odleglosc = nowa_odleglosc
                    print(f"  Aktualna odległość: {aktualna_odleglosc}")
                    if aktualna_odleglosc < najlepsza_odleglosc:
                        najlepsza_kombinacja = aktualna_kombinacja[:]
                        najlepsza_odleglosc = aktualna_odleglosc
                        print(f"  Najlepsza odległość: {najlepsza_odleglosc}")




        temperatura *= tempo_chlodzenia
        print(f"  Temperatura: {temperatura}")


        if temperatura < 0.01:
            break

    koniec = time.time()
    return najlepsza_odleglosc, najlepsza_kombinacja, round((koniec - start), 4)

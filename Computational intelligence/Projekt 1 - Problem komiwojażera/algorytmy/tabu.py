import math
import time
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
    return odleglosc + lista_miast[kombinacja[-1]][kombinacja[0]]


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

def tabu(lista_miast, kombinacja_poczatkowa, typ_ruchu, kryterium, liczba_kryterium, dlugosc):
    start = time.time()

    n = len(lista_miast)
    lista_tabu = pd.DataFrame(0, index=range(n), columns=range(n))
    najmniejsza_odleglosc = oblicz_odleglosc(lista_miast, kombinacja_poczatkowa)
    najmniejsza_kombinacja = list(kombinacja_poczatkowa)
    aktualna_kombinacja = najmniejsza_kombinacja
    liczba_iteracji = 0
    liczba_iteracji_bez_poprawy = 0

    while True:

        najmniejsza_opcja = math.inf
        kombinacja_opcja = aktualna_kombinacja

        if typ_ruchu == "insert":
            l = n
        else:
            l = n - 1

        for i in range(0, l):

            if typ_ruchu == "insert":
                k = 0
            else:
                k = i + 1

            for j in range(k, n):
                if i != j:
                    nowa_kombinacja = ruch(aktualna_kombinacja, typ_ruchu, i, j)
                    nowa_odleglosc = oblicz_odleglosc(lista_miast, nowa_kombinacja)

                    if (lista_tabu.loc[i, j] == 0 and nowa_odleglosc <= najmniejsza_opcja) or (
                            lista_tabu.loc[i, j] > 0 and nowa_odleglosc < najmniejsza_odleglosc):
                        najmniejsza_opcja = nowa_odleglosc
                        kombinacja_opcja = nowa_kombinacja
                        zrobiony_ruch = [i, j]
                else:
                    continue

        liczba_iteracji += 1

        if najmniejsza_odleglosc > najmniejsza_opcja:
            najmniejsza_odleglosc = najmniejsza_opcja
            najmniejsza_kombinacja = kombinacja_opcja
            liczba_iteracji_bez_poprawy = 0
        else:
            liczba_iteracji_bez_poprawy += 1

        aktualna_kombinacja = kombinacja_opcja

        lista_tabu = lista_tabu.applymap(lambda x: x - 1 if x > 0 else x)

        lista_tabu.loc[zrobiony_ruch[0], zrobiony_ruch[1]] = dlugosc

        if typ_ruchu != "insert":
            lista_tabu.loc[zrobiony_ruch[1], zrobiony_ruch[0]] = dlugosc
        print(liczba_iteracji_bez_poprawy)
        if (kryterium == "liczba iteracji" and liczba_iteracji >= liczba_kryterium) or (
                kryterium == "liczba iteracji bez poprawy" and liczba_iteracji_bez_poprawy >= liczba_kryterium):
            break
        else:
            continue
    koniec = time.time()
    print(liczba_iteracji)
    return najmniejsza_odleglosc, najmniejsza_kombinacja, (koniec - start) / 60

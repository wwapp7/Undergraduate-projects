import itertools
import random

import numpy as np

import mrowkowy
import wspolne as w

KOLUMNY = ["miasta", "liczba_mrowek", "liczba_iteracji", "rho", "Q", "powtorzenie", "ziarno", "odleglosc", "czas_s",
           "trasa", "trasa_zgodna"]
SIATKA = {
    48: {"liczba_mrowek": [10, 20, 50, 100], "liczba_iteracji": [10, 50, 100, 200]},
    76: {"liczba_mrowek": [10, 50, 100, 150], "liczba_iteracji": [10, 50, 100, 200]},
    127: {"liczba_mrowek": [10, 50, 100, 500], "liczba_iteracji": [10, 50, 100, 500]},
}
WSPOLCZYNNIKI_PAROWANIA = [0.05, 0.1, 0.5, 0.8]
Q = 1.0
POWTORZENIA = 3
DANE = {}


def inicjalizuj():
    for n in w.MIASTA:
        DANE[n] = mrowkowy.wczytaj_dane(w.plik_danych(n))


def klucz(r):
    return r["ziarno"]


def zadania():
    for n, s in SIATKA.items():
        for powt, mrowki, iteracje, (i_rho, rho) in itertools.product(
                range(1, POWTORZENIA + 1), s["liczba_mrowek"], s["liczba_iteracji"],
                enumerate(WSPOLCZYNNIKI_PAROWANIA)):
            yield {"miasta": n, "liczba_mrowek": mrowki, "liczba_iteracji": iteracje, "rho": rho, "Q": Q,
                   "powtorzenie": powt,
                   "ziarno": powt * 10 ** 10 + n * 10 ** 7 + mrowki * 10 ** 4 + iteracje * 10 + i_rho}


def uruchom(z):
    m = DANE[z["miasta"]]
    random.seed(z["ziarno"])
    np.random.seed(z["ziarno"] % 2 ** 32)
    odleglosc, trasa, czas = mrowkowy.algorytm_mrowkowy(m, z["liczba_mrowek"], z["liczba_iteracji"], z["rho"], z["Q"])
    return dict(z, odleglosc=odleglosc, czas_s=czas, trasa=w.zapis_trasy(trasa),
                trasa_zgodna=w.trasa_zgodna(m, trasa, odleglosc))


def main():
    args = w.argumenty("Algorytm mrówkowy")
    w.uruchom_eksperyment("mrowkowy.csv", KOLUMNY, list(zadania()), uruchom, args.procesy, klucz, inicjalizuj,
                          koszt=lambda z: z["liczba_mrowek"] * z["liczba_iteracji"] * z["miasta"] ** 2,
                          opis=lambda r: f"{r['miasta']} miast, {r['liczba_mrowek']} mrówek, "
                                         f"{r['liczba_iteracji']} iteracji, rho {r['rho']}",
                          od_nowa=args.od_nowa)
    w.porownaj_z_archiwum("mrowkowy.csv", klucz, "Algorytm mrówkowy")


if __name__ == "__main__":
    main()

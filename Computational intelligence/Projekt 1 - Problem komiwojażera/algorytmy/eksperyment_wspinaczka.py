import itertools
import random

import wspinaczka
import wspolne as w

KOLUMNY = ["miasta", "typ_ruchu", "liczba_startow", "liczba_iteracji", "powtorzenie", "ziarno", "czas_s",
           "odleglosc", "trasa", "trasa_zgodna"]
SIATKA = {
    48: {"liczba_startow": [5, 50, 100, 200], "liczba_iteracji": [10, 100, 1000, 10000]},
    76: {"liczba_startow": [5, 50, 100, 200], "liczba_iteracji": [10, 100, 1000, 20000]},
    127: {"liczba_startow": [5, 20, 50, 100], "liczba_iteracji": [10, 100, 1000, 50000]},
}
TYPY_RUCHU = ["swap", "insert", "invert"]
POWTORZENIA = 3
DANE = {}


def inicjalizuj():
    for n in w.MIASTA:
        DANE[n] = (wspinaczka.wczytaj_dane(w.plik_danych(n)), w.macierz(n))


def klucz(r):
    return r["ziarno"]


def zadania():
    for n, s in SIATKA.items():
        for typ, starty, iteracje, powt in itertools.product(TYPY_RUCHU, s["liczba_startow"], s["liczba_iteracji"],
                                                             range(1, POWTORZENIA + 1)):
            yield {"miasta": n, "typ_ruchu": typ, "liczba_startow": starty, "liczba_iteracji": iteracje,
                   "powtorzenie": powt, "ziarno": w.ziarno("wspinaczka", n, typ, starty, iteracje, powt)}


def uruchom(z):
    lista_miast, m = DANE[z["miasta"]]
    random.seed(z["ziarno"])
    trasa, odleglosc, czas = wspinaczka.wspinaczka_z_multistartem(lista_miast, z["typ_ruchu"], z["liczba_startow"],
                                                                 z["liczba_iteracji"])
    return dict(z, czas_s=round(czas, 4), odleglosc=odleglosc, trasa=w.zapis_trasy(trasa),
                trasa_zgodna=w.trasa_zgodna(m, trasa, odleglosc))


def main():
    args = w.argumenty("Wspinaczka z multistartem")
    w.uruchom_eksperyment("wspinaczka.csv", KOLUMNY, list(zadania()), uruchom, args.procesy, klucz, inicjalizuj,
                          koszt=lambda z: z["liczba_startow"] * z["liczba_iteracji"] * z["miasta"],
                          opis=lambda r: f"{r['miasta']} miast, {r['typ_ruchu']}, {r['liczba_startow']} startów, "
                                         f"{r['liczba_iteracji']} iteracji",
                          od_nowa=args.od_nowa)


if __name__ == "__main__":
    main()

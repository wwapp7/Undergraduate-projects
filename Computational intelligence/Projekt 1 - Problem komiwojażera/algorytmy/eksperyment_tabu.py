import itertools

import tabu
import wspolne as w
from trasy_startowe import STARTY_TABU, TRASY_STARTOWE

KOLUMNY = ["miasta", "trasa_startowa", "odleglosc_poczatkowa", "typ_ruchu", "kryterium", "wartosc_kryterium",
           "dlugosc_tabu", "czas_min", "odleglosc", "trasa", "trasa_zgodna"]
TYPY_RUCHU = ["swap", "insert", "invert"]
KRYTERIA = ["liczba iteracji", "liczba iteracji bez poprawy"]
WARTOSCI_KRYTERIUM = {48: [100, 500, 1000, 10000], 76: [50, 100, 500, 1000], 127: [50, 100, 500, 1000]}
DLUGOSCI_TABU = [10, 100, 500, 1000]
DANE = {}


def inicjalizuj():
    for n in w.MIASTA:
        DANE[n] = (tabu.wczytaj_dane(w.plik_danych(n)), w.macierz(n))


def klucz(r):
    return r["miasta"], r["trasa_startowa"], r["typ_ruchu"], r["kryterium"], r["wartosc_kryterium"], r["dlugosc_tabu"]


def klucz_porownania(r):
    return (r["miasta"], round(float(r["odleglosc_poczatkowa"]), 3), r["typ_ruchu"], r["kryterium"],
            r["wartosc_kryterium"], r["dlugosc_tabu"])


def zadania():
    for n, starty in STARTY_TABU.items():
        for start, typ, kryterium, wartosc, dlugosc in itertools.product(
                starty, TYPY_RUCHU, KRYTERIA, WARTOSCI_KRYTERIUM[n], DLUGOSCI_TABU):
            yield {"miasta": n, "trasa_startowa": start, "typ_ruchu": typ, "kryterium": kryterium,
                   "wartosc_kryterium": wartosc, "dlugosc_tabu": dlugosc}


def uruchom(z):
    lista_miast, m = DANE[z["miasta"]]
    start = list(TRASY_STARTOWE[z["miasta"]][z["trasa_startowa"]])
    odleglosc, trasa, czas = tabu.tabu(lista_miast, start, z["typ_ruchu"], z["kryterium"], z["wartosc_kryterium"],
                                       z["dlugosc_tabu"])
    return dict(z, odleglosc_poczatkowa=tabu.oblicz_odleglosc(lista_miast, start), czas_min=czas,
                odleglosc=odleglosc, trasa=w.zapis_trasy(trasa), trasa_zgodna=w.trasa_zgodna(m, trasa, odleglosc))


def main():
    args = w.argumenty("Tabu Search (deterministyczny przy ustalonej trasie początkowej)")
    w.uruchom_eksperyment("tabu.csv", KOLUMNY, list(zadania()), uruchom, args.procesy, klucz, inicjalizuj,
                          koszt=lambda z: z["wartosc_kryterium"] * z["miasta"] ** 3,
                          opis=lambda r: f"{r['miasta']} miast, start {r['trasa_startowa']}, {r['typ_ruchu']}, "
                                         f"{r['kryterium']} {r['wartosc_kryterium']}, tabu {r['dlugosc_tabu']}",
                          od_nowa=args.od_nowa)
    w.porownaj_z_archiwum("tabu.csv", klucz_porownania, "Tabu Search")


if __name__ == "__main__":
    main()

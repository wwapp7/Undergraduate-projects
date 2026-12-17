import itertools
import math
import random

import wspolne as w
import wyzarzanie
from trasy_startowe import STARTY_WYZARZANIE, TRASY_STARTOWE

KOLUMNY = ["miasta", "trasa_startowa", "odleglosc_poczatkowa", "typ_ruchu", "temperatura", "tempo_chlodzenia",
           "liczba_sasiadow", "powtorzenie", "ziarno", "odleglosc", "czas_s", "trasa", "trasa_zgodna"]
TYPY_RUCHU = ["swap", "insert", "invert"]
TEMPERATURY = [100.0, 500.0, 1000.0, 5000.0]
TEMPA_CHLODZENIA = [0.9, 0.95, 0.99, 0.999]
LICZBY_SASIADOW = [10, 100, 500, 1000]
DODATKOWE_127 = [
    ("invert", 1000.0, 0.9999, 100), ("invert", 1000.0, 0.9999, 500),
    ("invert", 1000.0, 0.99999, 100), ("invert", 1000.0, 0.99999, 500),
    ("invert", 10000.0, 0.9999, 100), ("swap", 100000.0, 0.999, 100),
    ("swap", 100000.0, 0.999, 1000), ("swap", 100000.0, 0.9999, 10),
]
POWTORZENIA = 3
LIMIT_ITERACJI = 10 ** 9
DANE = {}


def inicjalizuj():
    for n in w.MIASTA:
        DANE[n] = (wyzarzanie.wczytaj_dane(w.plik_danych(n)), w.macierz(n))


def klucz(r):
    return r["ziarno"]


def zadania():
    for n, starty in STARTY_WYZARZANIE.items():
        kombinacje = list(itertools.product(TYPY_RUCHU, TEMPERATURY, TEMPA_CHLODZENIA, LICZBY_SASIADOW))
        if n == 127:
            kombinacje += DODATKOWE_127
        for start, (typ, t0, tempo, sasiedzi), powt in itertools.product(starty, kombinacje,
                                                                          range(1, POWTORZENIA + 1)):
            yield {"miasta": n, "trasa_startowa": start, "typ_ruchu": typ, "temperatura": t0,
                   "tempo_chlodzenia": tempo, "liczba_sasiadow": sasiedzi, "powtorzenie": powt,
                   "ziarno": w.ziarno("wyzarzanie", n, start, typ, t0, tempo, sasiedzi, powt)}


def koszt(z):
    iteracje = math.ceil(math.log(0.01 / z["temperatura"]) / math.log(z["tempo_chlodzenia"]))
    return iteracje * z["liczba_sasiadow"] * z["miasta"]


def uruchom(z):
    lista_miast, m = DANE[z["miasta"]]
    start = list(TRASY_STARTOWE[z["miasta"]][z["trasa_startowa"]])
    random.seed(z["ziarno"])
    odleglosc, trasa, czas = wyzarzanie.symulowane_wyzarzanie(
        lista_miast, start, z["temperatura"], z["tempo_chlodzenia"], LIMIT_ITERACJI, z["typ_ruchu"],
        z["liczba_sasiadow"])
    return dict(z, odleglosc_poczatkowa=wyzarzanie.oblicz_odleglosc(lista_miast, start), odleglosc=odleglosc,
                czas_s=czas, trasa=w.zapis_trasy(trasa), trasa_zgodna=w.trasa_zgodna(m, trasa, odleglosc))


def main():
    args = w.argumenty("Symulowane wyżarzanie")
    w.uruchom_eksperyment("wyzarzanie.csv", KOLUMNY, list(zadania()), uruchom, args.procesy, klucz, inicjalizuj,
                          koszt=koszt,
                          opis=lambda r: f"{r['miasta']} miast, start {r['trasa_startowa']}, {r['typ_ruchu']}, "
                                         f"T={r['temperatura']}, chł. {r['tempo_chlodzenia']}, "
                                         f"{r['liczba_sasiadow']} sąsiadów",
                          od_nowa=args.od_nowa)


if __name__ == "__main__":
    main()

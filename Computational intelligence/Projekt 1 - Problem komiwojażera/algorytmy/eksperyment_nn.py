import nn
import wspolne as w

KOLUMNY = ["miasta", "miasto_startowe", "odleglosc", "czas_min", "trasa", "trasa_zgodna"]
DANE = {}


def inicjalizuj():
    for n in w.MIASTA:
        DANE[n] = (nn.wczytaj_dane(w.plik_danych(n)), w.macierz(n))


def klucz(r):
    return r["miasta"], r["miasto_startowe"]


def uruchom(z):
    lista_miast, m = DANE[z["miasta"]]
    odleglosc, czas, trasa = nn.nn(lista_miast.copy(), z["miasto_startowe"])
    return dict(z, odleglosc=float(odleglosc), czas_min=czas, trasa=w.zapis_trasy(trasa),
                trasa_zgodna=w.trasa_zgodna(m, trasa, odleglosc))


def main():
    args = w.argumenty("Algorytm najbliższego sąsiada dla wszystkich miast startowych")
    zadania = [{"miasta": n, "miasto_startowe": s} for n in w.MIASTA for s in range(1, n + 1)]
    w.uruchom_eksperyment("nn.csv", KOLUMNY, zadania, uruchom, args.procesy, klucz, inicjalizuj,
                          opis=lambda r: f"{r['miasta']} miast, start {r['miasto_startowe']}",
                          od_nowa=args.od_nowa)
    w.porownaj_z_archiwum("nn.csv", klucz, "Najbliższy sąsiad")


if __name__ == "__main__":
    main()

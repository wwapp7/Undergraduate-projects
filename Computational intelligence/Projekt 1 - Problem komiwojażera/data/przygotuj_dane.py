import argparse
import gzip
import math
import urllib.request
from pathlib import Path

from openpyxl import Workbook

KATALOG = Path(__file__).resolve().parent
INSTANCJE = {48: "att48", 76: "pr76", 127: "bier127"}
ZRODLA = [
    "https://comopt.ifi.uni-heidelberg.de/software/TSPLIB95/tsp/{nazwa}.tsp.gz",
    "https://raw.githubusercontent.com/mastqe/tsplib/master/{nazwa}.tsp",
]
KONTROLA = {48: 49840, 76: 150779.86312261975, 127: 393998.2758872465}


def pobierz(nazwa, katalog_lokalny=None):
    if katalog_lokalny:
        for plik in (Path(katalog_lokalny) / f"{nazwa}.tsp", Path(katalog_lokalny) / f"{nazwa}.tsp.gz"):
            if plik.exists():
                dane = plik.read_bytes()
                return (gzip.decompress(dane) if plik.suffix == ".gz" else dane).decode("ascii")
        raise FileNotFoundError(f"Brak pliku {nazwa}.tsp ani {nazwa}.tsp.gz w {katalog_lokalny}")
    bledy = []
    for wzor in ZRODLA:
        adres = wzor.format(nazwa=nazwa)
        try:
            with urllib.request.urlopen(adres, timeout=30) as odpowiedz:
                dane = odpowiedz.read()
            print(f"Pobrano {adres}")
            return (gzip.decompress(dane) if adres.endswith(".gz") else dane).decode("ascii")
        except Exception as blad:
            bledy.append(f"{adres}: {blad}")
    raise RuntimeError("Nie udało się pobrać instancji:\n" + "\n".join(bledy))


def wczytaj_tsp(tekst):
    naglowek, wspolrzedne, sekcja = {}, {}, False
    for linia in tekst.splitlines():
        linia = linia.strip()
        if not linia:
            continue
        if linia.startswith("NODE_COORD_SECTION"):
            sekcja = True
        elif linia.startswith("EOF"):
            break
        elif sekcja:
            numer, x, y = linia.split()[:3]
            wspolrzedne[int(numer)] = (float(x), float(y))
        elif ":" in linia:
            klucz, wartosc = linia.split(":", 1)
            naglowek[klucz.strip()] = wartosc.strip()
    return naglowek, wspolrzedne


def odleglosc(a, b, typ):
    dx, dy = a[0] - b[0], a[1] - b[1]
    if typ == "ATT":
        r = math.sqrt((dx * dx + dy * dy) / 10.0)
        t = int(r + 0.5)
        return t + 1 if t < r else t
    return math.sqrt(dx * dx + dy * dy)


def macierz(naglowek, wspolrzedne):
    typ = naglowek["EDGE_WEIGHT_TYPE"]
    if typ not in ("ATT", "EUC_2D"):
        raise ValueError(f"Nieobsługiwany typ odległości: {typ}")
    miasta = sorted(wspolrzedne)
    return [[0 if i == j else odleglosc(wspolrzedne[i], wspolrzedne[j], typ) for j in miasta] for i in miasta]


def zapisz(m, plik):
    wb = Workbook()
    ws = wb.active
    ws.title = "Arkusz1"
    n = len(m)
    ws.append([None] + list(range(1, n + 1)))
    for i, wiersz in enumerate(m, 1):
        ws.append([i] + wiersz)
    wb.save(plik)


def main():
    parser = argparse.ArgumentParser(description="Pobiera instancje att48, pr76 i bier127 z TSPLIB i zapisuje "
                                                 "macierze odległości jako data/Dane_TSP_<n>.xlsx")
    parser.add_argument("--z-katalogu", help="katalog z pobranymi wcześniej plikami .tsp lub .tsp.gz")
    args = parser.parse_args()

    for n, nazwa in INSTANCJE.items():
        naglowek, wspolrzedne = wczytaj_tsp(pobierz(nazwa, args.z_katalogu))
        if len(wspolrzedne) != n:
            raise ValueError(f"{nazwa}: oczekiwano {n} miast, wczytano {len(wspolrzedne)}")
        m = macierz(naglowek, wspolrzedne)
        trasa = sum(m[i][(i + 1) % n] for i in range(n))
        if abs(trasa - KONTROLA[n]) > 1e-6:
            raise ValueError(f"{nazwa}: długość trasy 1, 2, ..., n wynosi {trasa}, oczekiwano {KONTROLA[n]}")
        plik = KATALOG / f"Dane_TSP_{n}.xlsx"
        zapisz(m, plik)
        print(f"Zapisano {plik.name} ({nazwa}, {naglowek['EDGE_WEIGHT_TYPE']}, kontrola: {trasa})")


if __name__ == "__main__":
    main()

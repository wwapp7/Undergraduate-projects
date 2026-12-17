import argparse
import csv
import os
import shutil
import time
import zlib
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

KATALOG = Path(__file__).resolve().parent.parent
WYNIKI = KATALOG / "wyniki"
ARCHIWUM = WYNIKI / "archiwum"
MIASTA = (48, 76, 127)


def ziarno(*czesci):
    return zlib.crc32("-".join(str(c) for c in czesci).encode())


def plik_danych(n):
    return KATALOG / "data" / f"Dane_TSP_{n}.xlsx"


def macierz(n):
    return np.nan_to_num(pd.read_excel(plik_danych(n), header=0, index_col=0).to_numpy(dtype=float))


def trasa_zgodna(m, trasa, odleglosc):
    t = np.asarray(trasa, dtype=int) - 1
    if sorted(t.tolist()) != list(range(len(m))):
        return False
    return bool(abs(m[t, np.roll(t, -1)].sum() - float(odleglosc)) <= 1e-6 * max(1.0, abs(float(odleglosc))))


def zapis_trasy(trasa):
    return " ".join(str(int(m)) for m in trasa)


def argumenty(opis):
    parser = argparse.ArgumentParser(description=opis)
    parser.add_argument("--procesy", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    parser.add_argument("--od-nowa", action="store_true",
                        help="przenosi istniejące wyniki do wyniki/archiwum i liczy wszystko od początku")
    return parser.parse_args()


def _archiwizuj(sciezka):
    ARCHIWUM.mkdir(parents=True, exist_ok=True)
    cel = ARCHIWUM / sciezka.name
    if cel.exists():
        cel = ARCHIWUM / f"{sciezka.stem}_{int(time.time())}{sciezka.suffix}"
    shutil.move(str(sciezka), cel)
    print(f"Poprzednie wyniki przeniesiono do {cel}")


def _wczytaj_gotowe(sciezka, kolumny, klucz):
    if not sciezka.exists():
        return set()
    with open(sciezka, newline="", encoding="utf-8") as f:
        czytnik = csv.DictReader(f)
        gotowe = {klucz(w) for w in czytnik} if czytnik.fieldnames == kolumny else None
    if gotowe is None:
        _archiwizuj(sciezka)
        return set()
    return gotowe


def uruchom_eksperyment(plik, kolumny, zadania, funkcja, procesy, klucz, inicjalizator=None, koszt=None, opis=None,
                        od_nowa=False):
    sciezka = WYNIKI / plik
    if od_nowa and sciezka.exists():
        _archiwizuj(sciezka)
    gotowe = _wczytaj_gotowe(sciezka, kolumny, klucz)
    lista = [z for z in zadania if klucz({k: str(v) for k, v in z.items()}) not in gotowe]
    if koszt:
        lista.sort(key=koszt, reverse=True)
    print(f"{plik}: do wykonania {len(lista)} z {len(zadania)} uruchomień, procesy: {procesy}", flush=True)
    if not lista:
        return
    nowy = not sciezka.exists()
    WYNIKI.mkdir(exist_ok=True)
    start = time.time()
    with open(sciezka, "a", newline="", encoding="utf-8") as f, Pool(procesy, initializer=inicjalizator) as pula:
        zapis = csv.DictWriter(f, fieldnames=kolumny)
        if nowy:
            zapis.writeheader()
        for i, wiersz in enumerate(pula.imap_unordered(funkcja, lista), 1):
            zapis.writerow({k: wiersz[k] for k in kolumny})
            f.flush()
            tekst = opis(wiersz) if opis else ""
            print(f"[{i}/{len(lista)}] {tekst} -> {float(wiersz['odleglosc']):.1f}, "
                  f"minęło {(time.time() - start) / 60:.0f} min", flush=True)


def porownaj_z_archiwum(plik, klucz, opis):
    stary_plik = ARCHIWUM / plik
    if not stary_plik.exists():
        print(f"Brak pliku {stary_plik} – pominięto porównanie z pierwotnymi wynikami.")
        return
    with open(stary_plik, newline="", encoding="utf-8") as f:
        stare = {klucz(w): w for w in csv.DictReader(f)}
    with open(WYNIKI / plik, newline="", encoding="utf-8") as f:
        nowe = {klucz(w): w for w in csv.DictReader(f)}
    wspolne = [k for k in nowe if k in stare]
    zgodne = sum(
        abs(float(nowe[k]["odleglosc"]) - float(stare[k]["odleglosc"])) <= 1e-6 * float(stare[k]["odleglosc"])
        and nowe[k]["trasa"].replace(",", " ").split() == stare[k]["trasa"].replace(",", " ").split()
        for k in wspolne)
    print(f"{opis}: zgodność z pierwotnymi wynikami {zgodne}/{len(wspolne)} "
          f"(długość i trasa; uruchomień bez odpowiednika: {len(nowe) - len(wspolne)})")

import os

for zmienna in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[zmienna] = "1"

import argparse
import contextlib
import csv
import io
import itertools
import shutil
import time
import zlib
from multiprocessing import Pool
from pathlib import Path

import numpy as np

import siec_neuronowa as sn

KATALOG = Path(__file__).resolve().parent
PLIK = KATALOG / "wyniki" / "SiecNeuronowa_wyniki.csv"

LICZBY_DANYCH = [1000, 10000, 28000, 56000]
LICZBY_NEURONOW = [10, 20, 30, 50]
LICZBY_EPOK = [10, 20, 30, 50]
FUNKCJE = ["tanh", "sigmoid", "relu"]
POWTORZENIA = 3
WSPOLCZYNNIK_UCZENIA = 0.1

KOLUMNY = ["powtorzenie", "ziarno", "liczba_danych_treningowych", "liczba_warstw_ukrytych", "liczba_neuronow",
           "liczba_epok", "funkcja_aktywacji", "dokladnosc_walidacyjna", "dokladnosc_testowa", "czas_s"]

PODZIAL = {}


def inicjalizuj():
    PODZIAL.update(sn.podzial_danych())


def zadania():
    for powt, dane, neurony, epoki, funkcja in itertools.product(
            range(1, POWTORZENIA + 1), LICZBY_DANYCH, LICZBY_NEURONOW, LICZBY_EPOK, FUNKCJE):
        ziarno = zlib.crc32(f"{dane}-{neurony}-{epoki}-{funkcja}-{powt}".encode())
        yield {"powtorzenie": powt, "ziarno": ziarno, "liczba_danych_treningowych": dane,
               "liczba_warstw_ukrytych": 1, "liczba_neuronow": neurony, "liczba_epok": epoki,
               "funkcja_aktywacji": funkcja}


def uruchom(z):
    start = time.time()
    x_train, y_train = sn.zbior_treningowy(PODZIAL, z["liczba_danych_treningowych"], z["ziarno"])
    net = sn.zbuduj_siec(z["liczba_neuronow"], z["funkcja_aktywacji"], z["ziarno"])
    with contextlib.redirect_stdout(io.StringIO()), np.errstate(over="ignore"):
        net.fit(x_train, y_train, epochs=z["liczba_epok"], learning_rate=WSPOLCZYNNIK_UCZENIA)
        walidacja = sn.dokladnosc(net, *PODZIAL["walidacja"])
        test = sn.dokladnosc(net, *PODZIAL["test"])
    return dict(z, dokladnosc_walidacyjna=round(100 * walidacja, 2), dokladnosc_testowa=round(100 * test, 2),
                czas_s=round(time.time() - start, 1))


def gotowe_ziarna():
    if not PLIK.exists():
        return set()
    with open(PLIK, newline="", encoding="utf-8") as f:
        czytnik = csv.DictReader(f)
        if czytnik.fieldnames != KOLUMNY:
            archiwum = PLIK.parent / "archiwum"
            archiwum.mkdir(exist_ok=True)
            shutil.move(str(PLIK), archiwum / PLIK.name)
            print(f"Poprzednie wyniki przeniesiono do {archiwum / PLIK.name}")
            return set()
        return {int(w["ziarno"]) for w in czytnik}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--procesy", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    args = parser.parse_args()

    sn.load_data()
    gotowe = gotowe_ziarna()
    lista = [z for z in zadania() if z["ziarno"] not in gotowe]
    lista.sort(key=lambda z: z["liczba_danych_treningowych"] * z["liczba_epok"] * (z["liczba_neuronow"] + 25),
               reverse=True)
    print(f"Do wykonania: {len(lista)} sieci, procesy: {args.procesy}")

    nowy = not PLIK.exists()
    PLIK.parent.mkdir(exist_ok=True)
    start = time.time()
    with open(PLIK, "a", newline="", encoding="utf-8") as f, Pool(args.procesy, initializer=inicjalizuj) as pula:
        zapis = csv.DictWriter(f, fieldnames=KOLUMNY)
        if nowy:
            zapis.writeheader()
        for i, w in enumerate(pula.imap_unordered(uruchom, lista), 1):
            zapis.writerow(w)
            f.flush()
            print(f"[{i}/{len(lista)}] {w['liczba_danych_treningowych']} obrazów, {w['liczba_neuronow']} neuronów, "
                  f"{w['liczba_epok']} epok, {w['funkcja_aktywacji']}: walidacja {w['dokladnosc_walidacyjna']}%, "
                  f"test {w['dokladnosc_testowa']}% ({w['czas_s']:.0f} s), minęło {(time.time() - start) / 60:.0f} min",
                  flush=True)


if __name__ == "__main__":
    main()

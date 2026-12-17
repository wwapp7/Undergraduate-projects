import argparse
import contextlib
import csv
import io
import itertools
import os
import random
import shutil
import sys
import time
import zlib
from multiprocessing import Pool
from pathlib import Path

import numpy as np

KATALOG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

import genetyczny
import genetyczny_z_modyfikacjami

EKSPERYMENTY = {
    "podstawowy": {
        "plik": "GA_podstawowy.csv",
        "miasta": [48, 76, 127],
        "liczba_generacji": [100, 500, 1000, 10000],
        "populacja": [50, 100, 500, 1000],
        "mutacja": [0.1, 0.25, 0.3, 0.5],
        "powtorzenia": 3,
    },
    "modyfikacje": {
        "plik": "GA_modyfikacje_siatka.csv",
        "miasta": [48, 76],
        "liczba_generacji": [200, 500, 1000, 2000],
        "populacja": [50, 100, 500, 1000],
        "mutacja": [0.05, 0.1, 0.2, 0.5],
        "powtorzenia": 1,
        "max_iteracji": 10,
    },
}
SELEKCJE = ["turniejowa", "ruletkowa"]
KRZYZOWANIA = ["pmx", "ox"]
KOLUMNY = ["miasta", "liczba_generacji", "populacja", "mutacja", "selekcja", "krzyzowanie",
           "powtorzenie", "ziarno", "odleglosc", "czas_s", "trasa"]

DANE = {}


def inicjalizuj():
    for n in (48, 76, 127):
        DANE[n] = genetyczny.wczytaj_dane(KATALOG / "data" / f"Dane_TSP_{n}.xlsx")


def zadania(nazwa):
    e = EKSPERYMENTY[nazwa]
    for n, gen, pop, mut, sel, kr, powt in itertools.product(
            e["miasta"], e["liczba_generacji"], e["populacja"], e["mutacja"], SELEKCJE, KRZYZOWANIA,
            range(1, e["powtorzenia"] + 1)):
        ziarno = zlib.crc32(f"{nazwa}-{n}-{gen}-{pop}-{mut}-{sel}-{kr}-{powt}".encode())
        yield {"eksperyment": nazwa, "miasta": n, "liczba_generacji": gen, "populacja": pop, "mutacja": mut,
               "selekcja": sel, "krzyzowanie": kr, "powtorzenie": powt, "ziarno": ziarno}


def uruchom(z):
    modul = genetyczny if z["eksperyment"] == "podstawowy" else genetyczny_z_modyfikacjami
    dodatkowe = () if z["eksperyment"] == "podstawowy" else (EKSPERYMENTY["modyfikacje"]["max_iteracji"],)
    random.seed(z["ziarno"])
    np.random.seed(z["ziarno"])
    with contextlib.redirect_stdout(io.StringIO()):
        odleglosc, trasa, czas = modul.algorytm_genetyczny(
            DANE[z["miasta"]], z["populacja"], z["mutacja"], z["liczba_generacji"],
            getattr(modul, f"selekcja_{z['selekcja']}"), getattr(modul, f"krzyzowanie_{z['krzyzowanie']}"),
            *dodatkowe)
    wiersz = {k: z[k] for k in KOLUMNY if k in z}
    wiersz.update(odleglosc=round(float(odleglosc), 4), czas_s=round(czas, 3),
                  trasa=" ".join(str(int(m) + 1) for m in trasa))
    return wiersz


def przygotuj_plik(sciezka):
    if not sciezka.exists():
        return set()
    with open(sciezka, newline="", encoding="utf-8") as f:
        czytnik = csv.DictReader(f)
        if czytnik.fieldnames != KOLUMNY:
            archiwum = sciezka.parent / "archiwum"
            archiwum.mkdir(exist_ok=True)
            shutil.move(str(sciezka), archiwum / sciezka.name)
            print(f"Poprzednie wyniki przeniesiono do {archiwum / sciezka.name}")
            return set()
        return {int(w["ziarno"]) for w in czytnik}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--eksperyment", choices=["podstawowy", "modyfikacje", "oba"], default="oba")
    parser.add_argument("--procesy", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    parser.add_argument("--od-nowa", action="store_true")
    args = parser.parse_args()

    nazwy = ["podstawowy", "modyfikacje"] if args.eksperyment == "oba" else [args.eksperyment]
    pliki, lista = {}, []
    for nazwa in nazwy:
        sciezka = KATALOG / "wyniki" / EKSPERYMENTY[nazwa]["plik"]
        if args.od_nowa and sciezka.exists():
            archiwum = sciezka.parent / "archiwum"
            archiwum.mkdir(exist_ok=True)
            cel = archiwum / sciezka.name
            if cel.exists():
                cel = archiwum / f"{sciezka.stem}_{int(time.time())}{sciezka.suffix}"
            shutil.move(str(sciezka), cel)
            print(f"Poprzednie wyniki przeniesiono do {cel}")
        gotowe = przygotuj_plik(sciezka)
        pliki[nazwa] = sciezka
        lista += [z for z in zadania(nazwa) if z["ziarno"] not in gotowe]
    lista.sort(key=lambda z: z["populacja"] * z["liczba_generacji"] * z["miasta"], reverse=True)
    print(f"Do wykonania: {len(lista)} uruchomień, procesy: {args.procesy}")

    uchwyty = {}
    for nazwa, sciezka in pliki.items():
        nowy = not sciezka.exists()
        uchwyty[nazwa] = open(sciezka, "a", newline="", encoding="utf-8")
        zapis = csv.DictWriter(uchwyty[nazwa], fieldnames=KOLUMNY)
        if nowy:
            zapis.writeheader()
    start = time.time()
    try:
        with Pool(args.procesy, initializer=inicjalizuj) as pula:
            for i, (nazwa, wiersz) in enumerate(pula.imap_unordered(_uruchom_z_nazwa, lista), 1):
                csv.DictWriter(uchwyty[nazwa], fieldnames=KOLUMNY).writerow(wiersz)
                uchwyty[nazwa].flush()
                minelo = time.time() - start
                print(f"[{i}/{len(lista)}] {nazwa}: {wiersz['miasta']} miast, pop. {wiersz['populacja']}, "
                      f"gen. {wiersz['liczba_generacji']}, {wiersz['selekcja']}/{wiersz['krzyzowanie']} -> "
                      f"{wiersz['odleglosc']:.0f} ({wiersz['czas_s']:.0f} s), minęło {minelo / 60:.0f} min", flush=True)
    finally:
        for u in uchwyty.values():
            u.close()


def _uruchom_z_nazwa(z):
    return z["eksperyment"], uruchom(z)


if __name__ == "__main__":
    main()

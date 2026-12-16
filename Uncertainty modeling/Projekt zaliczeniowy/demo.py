import csv
import math
import os
import random
import time
from multiprocessing import Pool

import numpy as np
from PIL import Image

import main as m
from ray import Ray

KATALOG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "wyniki")
ROZDZIELCZOSC = 220
EPS = 1e-5


def kwadrat(x):
    return m.affine_multiplication(x, x)


def stala(c):
    return m.affine_constant(c)


def razy(c, x):
    return m.affine_multiplication(stala(c), x)


def sfera_afiniczna(x, y, z):
    return m.function(x, y, z)


def sfera(p):
    return p[0] ** 2 + p[1] ** 2 + p[2] ** 2 - 1.0


def torus_afiniczny(x, y, z, R=1.0, r=0.4):
    xy = m.affine_addition(kwadrat(x), kwadrat(y))
    s = m.affine_addition(m.affine_addition(xy, kwadrat(z)), stala(R * R - r * r))
    return m.affine_subtraction(kwadrat(s), razy(4 * R * R, xy))


def torus(p, R=1.0, r=0.4):
    xy = p[0] ** 2 + p[1] ** 2
    return (xy + p[2] ** 2 + R * R - r * r) ** 2 - 4 * R * R * xy


def tanglecube_afiniczny(x, y, z):
    wynik = stala(11.8)
    for a in (x, y, z):
        a2 = kwadrat(a)
        wynik = m.affine_addition(wynik, m.affine_subtraction(kwadrat(a2), razy(5.0, a2)))
    return wynik


def tanglecube(p):
    return sum(a ** 4 - 5 * a ** 2 for a in p) + 11.8


POWIERZCHNIE = {
    "sfera": {"afiniczna": sfera_afiniczna, "rzeczywista": sfera, "polowa_boku": 1.2,
              "odleglosc": 3.2, "kolor": (95, 168, 211)},
    "torus": {"afiniczna": torus_afiniczny, "rzeczywista": torus, "polowa_boku": 1.5,
              "odleglosc": 3.6, "kolor": (178, 24, 43)},
    "tanglecube": {"afiniczna": tanglecube_afiniczny, "rzeczywista": tanglecube, "polowa_boku": 2.5,
                   "odleglosc": 8.5, "kolor": (230, 162, 60)},
}

ALGORYTMY = ["I", "II", "III"]


def kamera(odleglosc):
    oko = odleglosc * np.array([0.55, 0.45, -0.70]) / np.linalg.norm([0.55, 0.45, -0.70])
    przod = -oko / np.linalg.norm(oko)
    prawo = np.cross(np.array([0.0, 1.0, 0.0]), przod)
    prawo /= np.linalg.norm(prawo)
    gora = np.cross(przod, prawo)
    return oko, przod, prawo, gora


def przeciecie(algorytm, promien, funkcja, polowa_boku, t_max):
    if algorytm == "I":
        return m.ray_intersect(promien, 0.0, t_max, EPS, funkcja)
    if algorytm == "II":
        return m.ray_intersect_with_cell_culling(promien, [-polowa_boku] * 3, [polowa_boku] * 3,
                                                 max_depth=4, eps=EPS, funkcja=funkcja)
    return m.ray_intersect_gpu(promien, 0.0, t_max, EPS, funkcja)


def gradient(f, p, h=1e-4):
    return np.array([(f(p + h * e) - f(p - h * e)) / (2 * h) for e in np.eye(3)])


def renderuj(nazwa, algorytm):
    cfg = POWIERZCHNIE[nazwa]
    licznik = [0]

    def funkcja(x, y, z):
        licznik[0] += 1
        return cfg["afiniczna"](x, y, z)

    oko, przod, prawo, gora = kamera(cfg["odleglosc"])
    t_max = cfg["odleglosc"] + 2 * math.sqrt(3) * cfg["polowa_boku"]
    swiatlo = -przod + 0.6 * gora - 0.4 * prawo
    swiatlo /= np.linalg.norm(swiatlo)
    obraz = np.full((ROZDZIELCZOSC, ROZDZIELCZOSC, 3), 255, dtype=np.uint8)
    t_mapa = np.full((ROZDZIELCZOSC, ROZDZIELCZOSC), np.nan)
    pole = 0.5 * math.tan(math.radians(25))
    odleglosc = 0.0
    start = time.perf_counter()
    for i in range(ROZDZIELCZOSC):
        for j in range(ROZDZIELCZOSC):
            u = (2 * (j + 0.5) / ROZDZIELCZOSC - 1) * pole * 2
            v = (1 - 2 * (i + 0.5) / ROZDZIELCZOSC) * pole * 2
            kierunek = przod + u * prawo + v * gora
            promien = Ray(oko, kierunek)
            t = przeciecie(algorytm, promien, funkcja, cfg["polowa_boku"], t_max)
            if t is None:
                continue
            t_mapa[i, j] = t
            punkt = promien.origin + t * promien.direction
            g = gradient(cfg["rzeczywista"], punkt)
            odleglosc = max(odleglosc, abs(cfg["rzeczywista"](punkt)) / np.linalg.norm(g))
            n = g / np.linalg.norm(g)
            if np.dot(n, promien.direction) > 0:
                n = -n
            jasnosc = 0.15 + 0.85 * max(0.0, float(np.dot(n, swiatlo)))
            obraz[i, j] = [min(255, int(c * jasnosc + 40 * jasnosc ** 8)) for c in cfg["kolor"]]
    czas = time.perf_counter() - start
    Image.fromarray(obraz).save(os.path.join(KATALOG, f"{nazwa}_algorytm_{algorytm}.png"))
    return t_mapa, czas, licznik[0], odleglosc


def dokladne_przeciecie_sfery(o, d):
    b = 2 * o @ d
    c = o @ o - 1
    delta = b * b - 4 * c
    if delta < 0:
        return None
    pierwiastki = [t for t in ((-b - math.sqrt(delta)) / 2, (-b + math.sqrt(delta)) / 2) if t >= 0]
    return min(pierwiastki) if pierwiastki else None


def test_sfery(liczba_promieni=1000):
    random.seed(2025)
    wyniki = {a: {"bledne_wykrycia": 0, "max_blad": 0.0, "trafienia": 0} for a in ALGORYTMY}
    for k in range(liczba_promieni):
        o = np.array([random.uniform(-2, 2), random.uniform(-2, 2), -3.0])
        d = np.array([random.uniform(-0.5, 0.5), random.uniform(-0.5, 0.5), 1.0])
        if k % 5 == 0:
            d[k % 2] = 0.0
        promien = Ray(o, d)
        dokladne = dokladne_przeciecie_sfery(promien.origin, promien.direction)
        for a in ALGORYTMY:
            t = przeciecie(a, promien, sfera_afiniczna, 2.0, 6.0)
            if (t is None) != (dokladne is None):
                wyniki[a]["bledne_wykrycia"] += 1
            elif t is not None:
                wyniki[a]["trafienia"] += 1
                wyniki[a]["max_blad"] = max(wyniki[a]["max_blad"], abs(t - dokladne))
    with open(os.path.join(KATALOG, "test_sfera.csv"), "w", newline="", encoding="utf-8") as plik:
        zapis = csv.writer(plik)
        zapis.writerow(["algorytm", "liczba_promieni", "trafienia", "bledne_wykrycia", "max_blad_t"])
        for a in ALGORYTMY:
            zapis.writerow([a, liczba_promieni, wyniki[a]["trafienia"], wyniki[a]["bledne_wykrycia"],
                            f"{wyniki[a]['max_blad']:.3e}"])
    return wyniki


def zadanie(para):
    return para, renderuj(*para)


if __name__ == "__main__":
    os.makedirs(KATALOG, exist_ok=True)
    print("Test zgodności dla sfery:", test_sfery())
    pary = [(nazwa, a) for nazwa in POWIERZCHNIE for a in ALGORYTMY]
    with Pool(min(2, os.cpu_count() or 1)) as pula:
        wyniki = dict(pula.map(zadanie, pary))
    wiersze = []
    for nazwa, a in pary:
        t_mapa, czas, ewaluacje, odleglosc = wyniki[(nazwa, a)]
        wzorzec = wyniki[(nazwa, "I")][0]
        oba = ~np.isnan(t_mapa) & ~np.isnan(wzorzec)
        roznica = np.abs(t_mapa[oba] - wzorzec[oba])
        niezgodne = int(np.sum(np.isnan(t_mapa) != np.isnan(wzorzec)))
        print(f"{nazwa:11s} algorytm {a:3s} czas {czas:6.1f} s, ewaluacje {ewaluacje}")
        wiersze.append([nazwa, a, ROZDZIELCZOSC ** 2, int(np.sum(~np.isnan(t_mapa))), ewaluacje, round(czas, 2),
                        niezgodne, int(np.sum(roznica > 1e-3)), f"{roznica.max():.3e}", f"{odleglosc:.3e}"])
    with open(os.path.join(KATALOG, "renderowanie.csv"), "w", newline="", encoding="utf-8") as plik:
        zapis = csv.writer(plik)
        zapis.writerow(["powierzchnia", "algorytm", "piksele", "trafienia", "ewaluacje_funkcji", "czas_s",
                        "piksele_niezgodne_z_I", "piksele_roznica_t_powyzej_1e-3", "max_roznica_t_wzgledem_I",
                        "max_odleglosc_od_powierzchni"])
        zapis.writerows(wiersze)

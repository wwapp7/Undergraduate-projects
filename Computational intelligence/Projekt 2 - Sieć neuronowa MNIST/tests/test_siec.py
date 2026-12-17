import contextlib
import io
import sys
import unittest
from pathlib import Path
from unittest import mock

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import siec_neuronowa as sn

LICZBA_TRENINGOWYCH = 600
LICZBA_WSZYSTKICH = 700


def syntetyczne_dane():
    indeksy = np.arange(LICZBA_WSZYSTKICH)
    dane = np.random.RandomState(123).randint(0, 256, size=(LICZBA_WSZYSTKICH, 784)).astype(np.uint8)
    dane[:, 0] = indeksy % 256
    dane[:, 1] = indeksy // 256
    etykiety = indeksy % 10
    return dane, etykiety


def odczytaj_indeksy(x):
    x = x.reshape(len(x), -1)
    return np.rint(x[:, 0] * 255).astype(int) + 256 * np.rint(x[:, 1] * 255).astype(int)


def siec_testowa(funkcja_aktywacji, ziarno=0, wejscia=6, ukryte=5, wyjscia=3):
    np.random.seed(ziarno)
    net = sn.Network()
    net.add(sn.FCLayer(wejscia, ukryte))
    net.add(sn.ActivationLayer(*sn.FUNKCJE_AKTYWACJI[funkcja_aktywacji]))
    net.add(sn.FCLayer(ukryte, wyjscia))
    net.add(sn.ActivationLayer(sn.tanh, sn.tanh_prime))
    net.use(sn.mse, sn.mse_prime)
    return net


def strata(net, x, y):
    wyjscie = x
    for warstwa in net.layers:
        wyjscie = warstwa.forward_propagation(wyjscie)
    return net.loss(y, wyjscie)


class TestFunkcjiAktywacji(unittest.TestCase):
    def test_pochodne_zgodne_z_roznicami_skonczonymi(self):
        x = np.linspace(-3, 3, 41)
        x = x[np.abs(x) > 1e-3]
        h = 1e-6
        for nazwa, (f, f_prim) in sn.FUNKCJE_AKTYWACJI.items():
            with self.subTest(funkcja=nazwa):
                numeryczna = (f(x + h) - f(x - h)) / (2 * h)
                np.testing.assert_allclose(f_prim(x), numeryczna, rtol=1e-5, atol=1e-7)

    def test_pochodna_mse(self):
        rng = np.random.RandomState(1)
        y, p = rng.rand(1, 10), rng.rand(1, 10)
        h = 1e-6
        numeryczna = np.array([
            (sn.mse(y, p + h * e) - sn.mse(y, p - h * e)) / (2 * h) for e in np.eye(10)
        ])
        np.testing.assert_allclose(sn.mse_prime(y, p).ravel(), numeryczna, rtol=1e-6)

    def test_to_categorical(self):
        np.testing.assert_array_equal(
            sn.to_categorical([2, 0, 1], 3),
            np.array([[0, 0, 1], [1, 0, 0], [0, 1, 0]], dtype=float),
        )


class TestSieci(unittest.TestCase):
    def test_propagacja_w_przod_zgodna_z_obliczeniem_recznym(self):
        for nazwa, (f, _) in sn.FUNKCJE_AKTYWACJI.items():
            with self.subTest(funkcja=nazwa):
                net = siec_testowa(nazwa)
                x = np.random.RandomState(2).rand(1, 6)
                w1, b1 = net.layers[0].weights, net.layers[0].bias
                w2, b2 = net.layers[2].weights, net.layers[2].bias
                oczekiwane = np.tanh(f(x @ w1 + b1) @ w2 + b2)
                np.testing.assert_allclose(net.predict([x])[0], oczekiwane, rtol=1e-12)

    def test_propagacja_wsteczna_zgodna_z_gradientem_numerycznym(self):
        rng = np.random.RandomState(3)
        x = rng.rand(1, 6)
        y = sn.to_categorical([1], 3)
        h = 1e-6
        for nazwa in sn.FUNKCJE_AKTYWACJI:
            with self.subTest(funkcja=nazwa):
                net = siec_testowa(nazwa, ziarno=4)
                parametry = [(w, p) for w in (net.layers[0], net.layers[2]) for p in ("weights", "bias")]
                numeryczne = []
                for warstwa, nazwa_parametru in parametry:
                    tablica = getattr(warstwa, nazwa_parametru)
                    gradient = np.zeros_like(tablica)
                    for indeks in np.ndindex(tablica.shape):
                        stara = tablica[indeks]
                        tablica[indeks] = stara + h
                        plus = strata(net, x, y)
                        tablica[indeks] = stara - h
                        minus = strata(net, x, y)
                        tablica[indeks] = stara
                        gradient[indeks] = (plus - minus) / (2 * h)
                    numeryczne.append(gradient)

                przed = [getattr(w, p).copy() for w, p in parametry]
                wyjscie = x
                for warstwa in net.layers:
                    wyjscie = warstwa.forward_propagation(wyjscie)
                blad = net.loss_prime(y, wyjscie)
                for warstwa in reversed(net.layers):
                    blad = warstwa.backward_propagation(blad, 1.0)
                analityczne = [p - getattr(w, n) for p, (w, n) in zip(przed, parametry)]

                for a, n in zip(analityczne, numeryczne):
                    np.testing.assert_allclose(a, n, rtol=1e-4, atol=1e-9)

    def test_uczenie_zmniejsza_blad(self):
        rng = np.random.RandomState(5)
        x = rng.rand(40, 1, 6)
        y = sn.to_categorical(rng.randint(0, 3, 40), 3).reshape(40, 1, 3)
        net = siec_testowa("tanh", ziarno=6)
        przed = np.mean([sn.mse(t, p) for t, p in zip(y, net.predict(x))])
        with contextlib.redirect_stdout(io.StringIO()):
            net.fit(x, y, epochs=20, learning_rate=0.1)
        po = np.mean([sn.mse(t, p) for t, p in zip(y, net.predict(x))])
        self.assertLess(po, przed)

    def test_zbuduj_siec_powtarzalna_dla_ziarna(self):
        a = sn.zbuduj_siec(20, "sigmoid", ziarno=7)
        b = sn.zbuduj_siec(20, "sigmoid", ziarno=7)
        c = sn.zbuduj_siec(20, "sigmoid", ziarno=8)
        for la, lb in zip(a.layers[::2], b.layers[::2]):
            np.testing.assert_array_equal(la.weights, lb.weights)
            np.testing.assert_array_equal(la.bias, lb.bias)
        self.assertFalse(np.array_equal(a.layers[0].weights, c.layers[0].weights))
        self.assertEqual(a.layers[0].weights.shape, (784, 20))
        self.assertEqual(a.layers[2].weights.shape, (20, 10))

    def test_dokladnosc_wsadowa_zgodna_z_predykcja_pojedyncza(self):
        rng = np.random.RandomState(9)
        x = rng.rand(50, 1, 784).astype("float32")
        y = sn.to_categorical(rng.randint(0, 10, 50), 10)
        net = sn.zbuduj_siec(15, "relu", ziarno=10)
        pojedyncze = np.array([np.argmax(p) for p in net.predict(x)])
        oczekiwana = np.mean(pojedyncze == np.argmax(y, axis=1))
        self.assertAlmostEqual(sn.dokladnosc(net, x, y), oczekiwana)
        y_idealne = sn.to_categorical(pojedyncze, 10)
        self.assertEqual(sn.dokladnosc(net, x, y_idealne), 1.0)


class TestPodzialuDanych(unittest.TestCase):
    def setUp(self):
        latki = [
            mock.patch.object(sn, "load_data", side_effect=syntetyczne_dane),
            mock.patch.object(sn, "LICZBA_TRENINGOWYCH_MNIST", LICZBA_TRENINGOWYCH),
        ]
        for latka in latki:
            latka.start()
            self.addCleanup(latka.stop)
        self.podzial = sn.podzial_danych(liczba_walidacyjnych=100, ziarno_walidacji=0)

    def test_zbior_testowy_to_ostatnie_obserwacje(self):
        x_test, y_test = self.podzial["test"]
        np.testing.assert_array_equal(odczytaj_indeksy(x_test), np.arange(LICZBA_TRENINGOWYCH, LICZBA_WSZYSTKICH))
        np.testing.assert_array_equal(np.argmax(y_test, axis=1), np.arange(LICZBA_TRENINGOWYCH, LICZBA_WSZYSTKICH) % 10)

    def test_zbior_walidacyjny_zbalansowany_i_z_czesci_treningowej(self):
        x_wal, y_wal = self.podzial["walidacja"]
        indeksy = odczytaj_indeksy(x_wal)
        self.assertEqual(len(np.unique(indeksy)), 100)
        self.assertTrue(np.all(indeksy < LICZBA_TRENINGOWYCH))
        np.testing.assert_array_equal(np.bincount(np.argmax(y_wal, axis=1), minlength=10), np.full(10, 10))

    def test_zbiory_rozlaczne_i_pokrywaja_czesc_treningowa(self):
        walidacja = set(odczytaj_indeksy(self.podzial["walidacja"][0]))
        test = set(odczytaj_indeksy(self.podzial["test"][0]))
        pula = set(self.podzial["pula"].tolist())
        self.assertFalse(pula & walidacja)
        self.assertFalse(pula & test)
        self.assertFalse(walidacja & test)
        self.assertEqual(pula | walidacja, set(range(LICZBA_TRENINGOWYCH)))

    def test_zbior_treningowy_z_puli_warstwowy_i_powtarzalny(self):
        x, y = sn.zbior_treningowy(self.podzial, 250, ziarno=1)
        indeksy = odczytaj_indeksy(x)
        self.assertEqual(len(indeksy), 250)
        self.assertEqual(len(np.unique(indeksy)), 250)
        self.assertTrue(set(indeksy) <= set(self.podzial["pula"].tolist()))
        np.testing.assert_array_equal(np.argmax(y, axis=1), indeksy % 10)
        np.testing.assert_array_equal(np.bincount(np.argmax(y, axis=1), minlength=10), np.full(10, 25))

        x2, _ = sn.zbior_treningowy(self.podzial, 250, ziarno=1)
        x3, _ = sn.zbior_treningowy(self.podzial, 250, ziarno=2)
        np.testing.assert_array_equal(x, x2)
        self.assertFalse(np.array_equal(odczytaj_indeksy(x3), indeksy))

    def test_podzial_powtarzalny_dla_ziarna(self):
        drugi = sn.podzial_danych(liczba_walidacyjnych=100, ziarno_walidacji=0)
        inny = sn.podzial_danych(liczba_walidacyjnych=100, ziarno_walidacji=1)
        np.testing.assert_array_equal(self.podzial["pula"], drugi["pula"])
        self.assertFalse(np.array_equal(self.podzial["pula"], inny["pula"]))


class TestPowtarzalnosciEksperymentu(unittest.TestCase):
    def test_ten_sam_wynik_dla_tych_samych_ziaren(self):
        with mock.patch.object(sn, "load_data", side_effect=syntetyczne_dane), \
                mock.patch.object(sn, "LICZBA_TRENINGOWYCH_MNIST", LICZBA_TRENINGOWYCH):
            podzial = sn.podzial_danych(liczba_walidacyjnych=100)

        def przebieg():
            x, y = sn.zbior_treningowy(podzial, 200, ziarno=3)
            net = sn.zbuduj_siec(10, "sigmoid", ziarno=3)
            with contextlib.redirect_stdout(io.StringIO()):
                net.fit(x, y, epochs=2, learning_rate=0.1)
            return net, sn.dokladnosc(net, *podzial["walidacja"])

        net_a, wynik_a = przebieg()
        net_b, wynik_b = przebieg()
        self.assertEqual(wynik_a, wynik_b)
        for la, lb in zip(net_a.layers[::2], net_b.layers[::2]):
            np.testing.assert_array_equal(la.weights, lb.weights)


if __name__ == "__main__":
    unittest.main()

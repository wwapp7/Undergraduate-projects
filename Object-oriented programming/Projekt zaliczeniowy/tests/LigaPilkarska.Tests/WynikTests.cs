using LigaPilkarska;

namespace LigaPilkarska.Tests
{
    public class WynikTests
    {
        static (Liga Liga, Mecz Mecz) PrzygotujMecz()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();
            return (liga, liga.Terminarz[0]);
        }

        [Fact]
        public void PoprawnyWynik_PrzechodziWalidacje()
        {
            var (_, mecz) = PrzygotujMecz();

            var wynik = DaneTestowe.Wynik(mecz, 2, 1);

            Assert.Equal(3, wynik.Gole.Count);
        }

        [Fact]
        public void GolZawodnikaSpozaBoiska_RzucaWyjatek()
        {
            var (_, mecz) = PrzygotujMecz();
            var rezerwowy = DaneTestowe.Numer(mecz.Gospodarz, 12);

            Assert.Throws<ZawodnikaNieByloNaBoiskuException>(() =>
                DaneTestowe.Wynik(mecz, 1, 0, new List<Gol> { new Gol(rezerwowy, 30, TypBramki.zGry) }));
        }

        [Fact]
        public void GolRezerwowegoPoWejsciu_JestPoprawny()
        {
            var (_, mecz) = PrzygotujMecz();
            var rezerwowy = DaneTestowe.Numer(mecz.Gospodarz, 12);
            var zmiany = new List<Zmiana> { new Zmiana(DaneTestowe.Numer(mecz.Gospodarz, 7), rezerwowy, 45) };

            var wynik = DaneTestowe.Wynik(mecz, 1, 0, new List<Gol> { new Gol(rezerwowy, 90, TypBramki.zGry) }, zmiany: zmiany);

            Assert.Single(wynik.Gole);
        }

        [Fact]
        public void GolRezerwowegoPrzedWejsciem_RzucaWyjatekMimoZeMinutyPorownaneJakoTekstBylyBy()
        {
            var (_, mecz) = PrzygotujMecz();
            var rezerwowy = DaneTestowe.Numer(mecz.Gospodarz, 12);
            var zmiany = new List<Zmiana> { new Zmiana(DaneTestowe.Numer(mecz.Gospodarz, 7), rezerwowy, 45) };

            Assert.Throws<ZawodnikaNieByloNaBoiskuException>(() =>
                DaneTestowe.Wynik(mecz, 1, 0, new List<Gol> { new Gol(rezerwowy, 9, TypBramki.zGry) }, zmiany: zmiany));
        }

        [Fact]
        public void GolZawodnikaPoZejsciu_RzucaWyjatek()
        {
            var (_, mecz) = PrzygotujMecz();
            var schodzacy = DaneTestowe.Numer(mecz.Gospodarz, 7);
            var zmiany = new List<Zmiana> { new Zmiana(schodzacy, DaneTestowe.Numer(mecz.Gospodarz, 12), 45) };

            Assert.Throws<ZawodnikaNieByloNaBoiskuException>(() =>
                DaneTestowe.Wynik(mecz, 1, 0, new List<Gol> { new Gol(schodzacy, 80, TypBramki.zGry) }, zmiany: zmiany));
        }

        [Fact]
        public void KarnyBezAsystyGdySaZmiany_JestPoprawny()
        {
            var (_, mecz) = PrzygotujMecz();
            var zmiany = new List<Zmiana>
            {
                new Zmiana(DaneTestowe.Numer(mecz.Gospodarz, 7), DaneTestowe.Numer(mecz.Gospodarz, 12), 60),
                new Zmiana(DaneTestowe.Numer(mecz.Przyjezdny, 7), DaneTestowe.Numer(mecz.Przyjezdny, 12), 61)
            };

            var wynik = DaneTestowe.Wynik(mecz, 1, 0, new List<Gol> { new Gol(DaneTestowe.Numer(mecz.Gospodarz, 9), 70, TypBramki.Karny) }, zmiany: zmiany);

            Assert.Null(wynik.Gole[0].Asystujacy);
        }

        [Fact]
        public void DrugaZmianaDruzyny_JestSprawdzanaPoprawnie()
        {
            var (_, mecz) = PrzygotujMecz();
            var zmiany = new List<Zmiana>
            {
                new Zmiana(DaneTestowe.Numer(mecz.Gospodarz, 7), DaneTestowe.Numer(mecz.Gospodarz, 12), 46),
                new Zmiana(DaneTestowe.Numer(mecz.Gospodarz, 1), DaneTestowe.Numer(mecz.Gospodarz, 13), 70)
            };

            var wynik = DaneTestowe.Wynik(mecz, 1, 0, new List<Gol> { new Gol(DaneTestowe.Numer(mecz.Gospodarz, 12), 80, TypBramki.zGry) }, zmiany: zmiany);

            Assert.Equal(2, wynik.Zmiany.Count);
        }

        [Fact]
        public void GoleNieZgadzajaSieZWynikiemDruzyny_RzucaWyjatek()
        {
            var (_, mecz) = PrzygotujMecz();
            var gole = new List<Gol> { new Gol(DaneTestowe.Numer(mecz.Przyjezdny, 9), 30, TypBramki.zGry) };

            Assert.Throws<NieprawidlowoWprowadzonyWynikException>(() => DaneTestowe.Wynik(mecz, 1, 0, gole));
        }

        [Fact]
        public void AsystaZawodnikaPrzeciwnejDruzyny_RzucaWyjatek()
        {
            var (_, mecz) = PrzygotujMecz();
            var gole = new List<Gol> { new Gol(DaneTestowe.Numer(mecz.Gospodarz, 9), DaneTestowe.Numer(mecz.Przyjezdny, 8), 30, TypBramki.zGry) };

            Assert.Throws<NieprawidlowoWprowadzonyWynikException>(() => DaneTestowe.Wynik(mecz, 1, 0, gole));
        }

        [Fact]
        public void SkladZ10Zawodnikow_RzucaWyjatek()
        {
            var (_, mecz) = PrzygotujMecz();

            Assert.Throws<BlednieWprowadzonySkladException>(() =>
                new Wynik(mecz, new List<int> { 0, 0 }, new List<Gol>(), new List<Kartka>(), new List<Zmiana>(), 100,
                    DaneTestowe.Sklad(mecz.Gospodarz).Take(10).ToList(), DaneTestowe.Sklad(mecz.Przyjezdny)));
        }

        [Fact]
        public void SkladZZawodnikiemInnejDruzyny_RzucaWyjatek()
        {
            var (_, mecz) = PrzygotujMecz();
            var sklad = DaneTestowe.Sklad(mecz.Gospodarz);
            sklad[10] = DaneTestowe.Numer(mecz.Przyjezdny, 11);

            Assert.Throws<BlednieWprowadzonySkladException>(() =>
                new Wynik(mecz, new List<int> { 0, 0 }, new List<Gol>(), new List<Kartka>(), new List<Zmiana>(), 100,
                    sklad, DaneTestowe.Sklad(mecz.Przyjezdny)));
        }

        [Fact]
        public void SkladZDwomaBramkarzami_RzucaWyjatek()
        {
            var (_, mecz) = PrzygotujMecz();
            var sklad = DaneTestowe.Sklad(mecz.Gospodarz);
            sklad[10] = DaneTestowe.Numer(mecz.Gospodarz, 13);

            Assert.Throws<BlednieWprowadzonySkladException>(() =>
                new Wynik(mecz, new List<int> { 0, 0 }, new List<Gol>(), new List<Kartka>(), new List<Zmiana>(), 100,
                    sklad, DaneTestowe.Sklad(mecz.Przyjezdny)));
        }

        [Fact]
        public void ZaDuzoBiletow_RzucaWyjatek()
        {
            var (_, mecz) = PrzygotujMecz();

            Assert.Throws<BlednaLiczbaSprzedanychBiletowException>(() =>
                new Wynik(mecz, new List<int> { 0, 0 }, new List<Gol>(), new List<Kartka>(), new List<Zmiana>(), mecz.Stadion.Pojemnosc + 1,
                    DaneTestowe.Sklad(mecz.Gospodarz), DaneTestowe.Sklad(mecz.Przyjezdny)));
        }

        [Fact]
        public void GolPoCzerwonejKartce_RzucaWyjatek()
        {
            var (_, mecz) = PrzygotujMecz();
            var zawodnik = DaneTestowe.Numer(mecz.Gospodarz, 9);
            var kartki = new List<Kartka> { new Kartka(zawodnik, 30, TypKartki.czerwona) };

            Assert.Throws<ZawodnikaNieByloNaBoiskuException>(() =>
                DaneTestowe.Wynik(mecz, 1, 0, new List<Gol> { new Gol(zawodnik, 50, TypBramki.zGry) }, kartki));
        }

        [Fact]
        public void KartkaDlaRezerwowegoKtoryNieWszedl_RzucaWyjatek()
        {
            var (_, mecz) = PrzygotujMecz();
            var kartki = new List<Kartka> { new Kartka(DaneTestowe.Numer(mecz.Gospodarz, 12), 30, TypKartki.zolta) };

            Assert.Throws<ZawodnikaNieByloNaBoiskuException>(() => DaneTestowe.Wynik(mecz, 0, 0, kartki: kartki));
        }

        [Theory]
        [InlineData(0)]
        [InlineData(121)]
        public void MinutaSpozaZakresu_RzucaWyjatek(int minuta)
        {
            var (_, mecz) = PrzygotujMecz();

            Assert.Throws<NieprawidlowoWprowadzonyWynikException>(() =>
                DaneTestowe.Wynik(mecz, 1, 0, new List<Gol> { new Gol(DaneTestowe.Numer(mecz.Gospodarz, 9), minuta, TypBramki.zGry) }));
        }

        [Fact]
        public void ZmianaZawodnikaInnejDruzyny_RzucaWyjatek()
        {
            var (_, mecz) = PrzygotujMecz();
            var zmiany = new List<Zmiana> { new Zmiana(DaneTestowe.Numer(mecz.Gospodarz, 7), DaneTestowe.Numer(mecz.Przyjezdny, 12), 60) };

            Assert.Throws<NieprawidlowoWprowadzonyWynikException>(() => DaneTestowe.Wynik(mecz, 0, 0, zmiany: zmiany));
        }
    }
}

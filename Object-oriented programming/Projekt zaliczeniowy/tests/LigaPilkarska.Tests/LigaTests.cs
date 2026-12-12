using LigaPilkarska;

namespace LigaPilkarska.Tests
{
    public class LigaTests
    {
        [Fact]
        public void DodajWynik_AktualizujeTabeleIStatystyki()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();
            var mecz = liga.Terminarz[0];

            liga.DodajWynik(DaneTestowe.Wynik(mecz, 2, 1));

            Assert.Equal(3, mecz.Gospodarz.Punkty);
            Assert.Equal(0, mecz.Przyjezdny.Punkty);
            Assert.Equal(1, mecz.Gospodarz.BilansBramek);
            Assert.Equal(-1, mecz.Przyjezdny.BilansBramek);
            Assert.Same(mecz.Gospodarz, liga.Tabela[0]);
            Assert.Equal(2, DaneTestowe.Numer(mecz.Gospodarz, 10).LiczbaGoli);
            Assert.Equal(2, DaneTestowe.Numer(mecz.Gospodarz, 8).LiczbaAsyst);
            Assert.Equal(1, DaneTestowe.Numer(mecz.Przyjezdny, 9).LiczbaGoli);
            Assert.DoesNotContain(mecz, liga.Terminarz);
            Assert.Single(liga.Wyniki);
        }

        [Fact]
        public void DodajWynik_RemisDajePoPunkcie()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();
            var mecz = liga.Terminarz[0];

            liga.DodajWynik(DaneTestowe.Wynik(mecz, 1, 1));

            Assert.Equal(1, mecz.Gospodarz.Punkty);
            Assert.Equal(1, mecz.Przyjezdny.Punkty);
        }

        [Fact]
        public void DodajWynik_CzysteKontoDostajeTylkoBramkarzZeSkladu()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();
            var mecz = liga.Terminarz[0];

            liga.DodajWynik(DaneTestowe.Wynik(mecz, 1, 0));

            Assert.Equal(1, DaneTestowe.Numer(mecz.Gospodarz, 1).LiczbaCzystychKont);
            Assert.Equal(0, DaneTestowe.Numer(mecz.Gospodarz, 13).LiczbaCzystychKont);
            Assert.Equal(0, DaneTestowe.Numer(mecz.Przyjezdny, 1).LiczbaCzystychKont);
        }

        [Fact]
        public void DodajWynik_TegoSamegoMeczuDrugiRazRzucaWyjatek()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();
            var mecz = liga.Terminarz[0];
            liga.DodajWynik(DaneTestowe.Wynik(mecz, 1, 0));

            Assert.Throws<NieprawidlowoWprowadzonyWynikException>(() => liga.DodajWynik(DaneTestowe.Wynik(mecz, 1, 0)));
            Assert.Equal(3, mecz.Gospodarz.Punkty);
        }

        [Fact]
        public void DodajWynik_KartkiLiczaSieZawodnikowiISedziemu()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();
            var mecz = liga.Terminarz[0];
            var zawodnik = DaneTestowe.Numer(mecz.Gospodarz, 4);
            var kartki = new List<Kartka> { new Kartka(zawodnik, 20, TypKartki.zolta), new Kartka(zawodnik, 70, TypKartki.zolta) };

            liga.DodajWynik(DaneTestowe.Wynik(mecz, 0, 0, kartki: kartki));

            Assert.Equal(2, zawodnik.LiczbaZoltychKartek);
            Assert.Equal(2, mecz.SedziaGlowny.DaneZolteKartki);
        }

        [Fact]
        public void Klasyfikacja_RemisyMajaTaSamaPozycje()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();
            var mecze = liga.Terminarz.Take(2).ToList();
            liga.DodajWynik(DaneTestowe.Wynik(mecze[0], 2, 1));
            liga.DodajWynik(DaneTestowe.Wynik(mecze[1], 2, 0));

            var strzelcy = liga.Klasyfikacja(RodzajKlasyfikacji.Bramki);

            Assert.Equal(new[] { 1, 1, 3 }, strzelcy.Select(w => w.Pozycja).ToArray());
            Assert.Equal(new[] { 2, 2, 1 }, strzelcy.Select(w => w.Liczba).ToArray());
        }

        [Fact]
        public void Klasyfikacja_PustaGdyNieMaWynikow()
        {
            var liga = DaneTestowe.Liga(4);

            Assert.Empty(liga.Klasyfikacja(RodzajKlasyfikacji.Asysty));
        }

        [Fact]
        public void ZapisIOdczytXml_ZachowujeReferencjeIPozwalaDodawacWyniki()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();
            liga.DodajWynik(DaneTestowe.Wynik(liga.Terminarz[0], 2, 1));
            string plik = Path.Combine(Path.GetTempPath(), $"liga-{Guid.NewGuid()}.xml");

            try
            {
                liga.ZapisXml(plik);
                var wczytana = Liga.OdczytXml(plik);

                Assert.Equal(liga.Terminarz.Count, wczytana.Terminarz.Count);
                Assert.Single(wczytana.Wyniki);
                foreach (var mecz in wczytana.Terminarz)
                {
                    Assert.Contains(mecz.Gospodarz, wczytana.Zespoly);
                    Assert.Same(mecz.Gospodarz.Stadion, mecz.Stadion);
                    Assert.Contains(mecz.SedziaGlowny, wczytana.SedziowieGlowni);
                }
                var wynik = wczytana.Wyniki[0];
                Assert.Contains(wynik.Mecz.Gospodarz, wczytana.Zespoly);
                Assert.Same(wynik.Gole[0].Strzelec, wynik.Mecz.Gospodarz.Zawodnicy.First(p => p.Equals(wynik.Gole[0].Strzelec)));

                var nastepny = wczytana.Terminarz[0];
                int punktyPrzed = nastepny.Gospodarz.Punkty;
                wczytana.DodajWynik(DaneTestowe.Wynik(nastepny, 1, 0));

                var wTabeli = wczytana.Tabela.Single(d => d.Nazwa == nastepny.Gospodarz.Nazwa);
                Assert.Equal(punktyPrzed + 3, wTabeli.Punkty);
                Assert.True(Mecz.Licznik > wczytana.Terminarz.Concat(wczytana.Wyniki.Select(w => w.Mecz)).Max(m => m.Id));
            }
            finally
            {
                File.Delete(plik);
            }
        }

        [Fact]
        public void NowySezon_WymieniaSpadajacegoNaBeniaminkaIZerujeStatystyki()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();
            foreach (var mecz in liga.Terminarz.ToList())
            {
                liga.DodajWynik(DaneTestowe.Wynik(mecz, 1, 0));
            }
            var ostatni = liga.Tabela.Last();
            var noweTerminy = DaneTestowe.TerminyLigi(4).Select(t => t.AddYears(1)).ToList();
            var beniaminek = DaneTestowe.Druzyna("Beniaminek", noweTerminy);
            var sroda = noweTerminy.Where((t, i) => i % 2 == 0).ToList();
            var czwartek = noweTerminy.Where((t, i) => i % 2 == 1).ToList();

            liga.NowySezon(new List<Druzyna> { beniaminek }, noweTerminy,
                new List<SedziaGlowny> { new SedziaGlowny("A", "A", DateTime.Today, sroda), new SedziaGlowny("B", "B", DateTime.Today, czwartek) },
                new List<SedziaBoczny>
                {
                    new SedziaBoczny("C", "C", DateTime.Today, sroda), new SedziaBoczny("D", "D", DateTime.Today, sroda),
                    new SedziaBoczny("E", "E", DateTime.Today, czwartek), new SedziaBoczny("F", "F", DateTime.Today, czwartek)
                });

            Assert.DoesNotContain(ostatni, liga.Zespoly);
            Assert.Contains(beniaminek, liga.Zespoly);
            Assert.All(liga.Zespoly, d => Assert.Equal(0, d.Punkty));
            Assert.Empty(liga.Wyniki);
            Assert.Empty(liga.Klasyfikacja(RodzajKlasyfikacji.Bramki));

            liga.GenerujTerminarz();
            Assert.Equal(12, liga.Terminarz.Count);
        }

        [Fact]
        public void NowySezon_ZlaLiczbaBeniaminkowRzucaWyjatekINicNieZmienia()
        {
            var liga = DaneTestowe.Liga(4);
            var przed = liga.Zespoly.ToList();

            Assert.Throws<BlednaLiczbaZespolowException>(() =>
                liga.NowySezon(new List<Druzyna>(), DaneTestowe.TerminyLigi(4), new List<SedziaGlowny>(), new List<SedziaBoczny>()));
            Assert.Equal(przed, liga.Zespoly);
        }

        [Fact]
        public void UsunZawodnika_KtoregoNieMaRzucaWyjatek()
        {
            var terminy = DaneTestowe.TerminyLigi(2);
            var a = DaneTestowe.Druzyna("A", terminy);
            var b = DaneTestowe.Druzyna("B", terminy);

            Assert.Throws<BrakTakiejOsobyNaLiscieException>(() => a.UsunZawodnika(b.Zawodnicy[0]));
        }
    }
}

using LigaPilkarska;

namespace LigaPilkarska.Tests
{
    public class TerminarzTests
    {
        [Theory]
        [InlineData(2)]
        [InlineData(4)]
        [InlineData(6)]
        [InlineData(8)]
        [InlineData(10)]
        public void GenerujTerminarz_KazdaParaGraDwaRazyRazUSiebieRazNaWyjezdzie(int liczbaDruzyn)
        {
            var liga = DaneTestowe.Liga(liczbaDruzyn);

            liga.GenerujTerminarz();

            Assert.Equal(liczbaDruzyn * (liczbaDruzyn - 1), liga.Terminarz.Count);
            foreach (var a in liga.Zespoly)
            {
                foreach (var b in liga.Zespoly.Where(d => d != a))
                {
                    Assert.Single(liga.Terminarz, m => m.Gospodarz == a && m.Przyjezdny == b);
                }
            }
        }

        [Theory]
        [InlineData(4)]
        [InlineData(6)]
        [InlineData(8)]
        [InlineData(10)]
        public void GenerujTerminarz_KazdaDruzynaGraDokladnieRazWTygodniu(int liczbaDruzyn)
        {
            var liga = DaneTestowe.Liga(liczbaDruzyn);

            liga.GenerujTerminarz();

            foreach (var tydzien in liga.Terminarz.GroupBy(m => System.Globalization.ISOWeek.GetWeekOfYear(m.Termin)))
            {
                foreach (var druzyna in liga.Zespoly)
                {
                    Assert.Single(tydzien, m => m.CzyGra(druzyna));
                }
            }
        }

        [Fact]
        public void GenerujTerminarz_KazdyMeczMaInnyTerminISedziowNiePrzydzielaSieDwaRazy()
        {
            var liga = DaneTestowe.Liga(6);

            liga.GenerujTerminarz();

            Assert.Equal(liga.Terminarz.Count, liga.Terminarz.Select(m => m.Termin).Distinct().Count());
            foreach (var mecz in liga.Terminarz)
            {
                Assert.NotEqual(mecz.SedziowieBoczni[0], mecz.SedziowieBoczni[1]);
            }
            foreach (var tydzien in liga.Terminarz.GroupBy(m => System.Globalization.ISOWeek.GetWeekOfYear(m.Termin)))
            {
                Assert.Equal(tydzien.Count(), tydzien.Select(m => m.SedziaGlowny).Distinct().Count());
            }
        }

        [Fact]
        public void GenerujTerminarz_NieZalezyOdWspoldzielonychListTerminow()
        {
            var terminy = DaneTestowe.TerminyLigi(4);
            var druzyny = Enumerable.Range(1, 4).Select(i => DaneTestowe.Druzyna($"K{i}", terminy)).ToList();
            var sroda = terminy.Where((t, i) => i % 2 == 0).ToList();
            var czwartek = terminy.Where((t, i) => i % 2 == 1).ToList();
            var liga = new Liga(druzyny,
                new List<SedziaGlowny> { new SedziaGlowny("A", "A", DateTime.Today, sroda), new SedziaGlowny("B", "B", DateTime.Today, czwartek) },
                new List<SedziaBoczny>
                {
                    new SedziaBoczny("C", "C", DateTime.Today, sroda), new SedziaBoczny("D", "D", DateTime.Today, sroda),
                    new SedziaBoczny("E", "E", DateTime.Today, czwartek), new SedziaBoczny("F", "F", DateTime.Today, czwartek)
                },
                terminy);

            liga.GenerujTerminarz();

            Assert.Equal(12, liga.Terminarz.Select(m => m.Termin).Distinct().Count());
            Assert.Equal(12, liga.TerminyMeczy.Count);
        }

        [Fact]
        public void GenerujTerminarz_DrugiRazRzucaWyjatek()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();

            Assert.Throws<InvalidOperationException>(() => liga.GenerujTerminarz());
        }

        [Fact]
        public void TenSamTydzien_SobotaINiedzielaToTenSamTydzien()
        {
            Assert.True(Liga.TenSamTydzien(new DateTime(2025, 1, 11), new DateTime(2025, 1, 12)));
            Assert.False(Liga.TenSamTydzien(new DateTime(2025, 1, 12), new DateTime(2025, 1, 13)));
        }

        [Fact]
        public void TerminyMeczy_ZlaLiczbaTerminowRzucaWyjatek()
        {
            var terminy = DaneTestowe.TerminyLigi(4);

            var ex = Assert.Throws<BrakPotrzebnychTerminowException>(() =>
                new Liga(Enumerable.Range(1, 4).Select(i => DaneTestowe.Druzyna($"K{i}", terminy)).ToList(),
                    new List<SedziaGlowny>(), new List<SedziaBoczny>(), terminy.Take(10).ToList()));
            Assert.Contains("12", ex.Message);
        }

        [Fact]
        public void TerminyMeczy_KolejkaRozbitaNaDwaTygodnieRzucaWyjatek()
        {
            var terminy = DaneTestowe.TerminyLigi(4);
            terminy[1] = terminy[1].AddDays(8);

            Assert.Throws<BrakPotrzebnychTerminowException>(() =>
                new Liga(Enumerable.Range(1, 4).Select(i => DaneTestowe.Druzyna($"K{i}", terminy)).ToList(),
                    new List<SedziaGlowny>(), new List<SedziaBoczny>(), terminy));
        }

        [Fact]
        public void Zespoly_NieparzystaLiczbaRzucaWyjatek()
        {
            var terminy = DaneTestowe.TerminyLigi(4);

            Assert.Throws<BlednaLiczbaZespolowException>(() =>
                new Liga(Enumerable.Range(1, 3).Select(i => DaneTestowe.Druzyna($"K{i}", terminy)).ToList(),
                    new List<SedziaGlowny>(), new List<SedziaBoczny>(), terminy));
        }

        [Fact]
        public void SedziowieGlowni_DwaTerminyWTymSamymTygodniuRzucaWyjatek()
        {
            var liga = DaneTestowe.Liga(4);
            var terminy = liga.TerminyMeczy;

            Assert.Throws<NieprawidlowyTerminarzSedziegoException>(() =>
                liga.SedziowieGlowni = new List<SedziaGlowny> { new SedziaGlowny("X", "Y", DateTime.Today, new List<DateTime> { terminy[0], terminy[1] }) });
        }

        [Fact]
        public void SedziowieGlowni_BrakSedziegoNaKtorysMeczRzucaWyjatek()
        {
            var liga = DaneTestowe.Liga(4);
            var tylkoPierwszyTermin = new List<DateTime> { liga.TerminyMeczy[0] };

            Assert.Throws<BrakPotrzebnychTerminowException>(() =>
                liga.SedziowieGlowni = new List<SedziaGlowny> { new SedziaGlowny("X", "Y", DateTime.Today, tylkoPierwszyTermin) });
        }

        [Fact]
        public void SedziowieBoczni_WystarczajacaLiczbaPrzechodziWalidacje()
        {
            var liga = DaneTestowe.Liga(4);
            var wszystkie = liga.TerminyMeczy;
            var boczni = new List<SedziaBoczny>
            {
                new SedziaBoczny("A", "A", DateTime.Today, new List<DateTime>(wszystkie)),
                new SedziaBoczny("B", "B", DateTime.Today, new List<DateTime>(wszystkie))
            };

            liga.SedziowieBoczni = boczni;

            Assert.Equal(2, liga.SedziowieBoczni.Count);
        }

        [Fact]
        public void SedziowieBoczni_TylkoJedenDostepnyRzucaWyjatek()
        {
            var liga = DaneTestowe.Liga(4);
            var boczni = new List<SedziaBoczny>
            {
                new SedziaBoczny("A", "A", DateTime.Today, new List<DateTime>(liga.TerminyMeczy)),
                new SedziaBoczny("B", "B", DateTime.Today, new List<DateTime>(liga.TerminyMeczy.Skip(1)))
            };

            Assert.Throws<BrakPotrzebnychTerminowException>(() => liga.SedziowieBoczni = boczni);
        }

        [Fact]
        public void PrzelozMecz_ZmieniaTerminISortujeTerminarz()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();
            var mecz = liga.Terminarz[0];
            var nowyTermin = liga.Terminarz.Last().Termin.AddDays(7);

            liga.PrzelozMecz(mecz, nowyTermin);

            Assert.Equal(nowyTermin, mecz.Termin);
            Assert.Same(mecz, liga.Terminarz.Last());
        }

        [Fact]
        public void PrzelozMecz_DruzynaMaJuzMeczTegoDniaRzucaWyjatek()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();
            var mecz = liga.Terminarz[0];
            var innyMeczDruzyny = liga.Terminarz.Skip(1).First(m => m.CzyGra(mecz.Gospodarz));

            Assert.Throws<KolizjaTerminuException>(() => liga.PrzelozMecz(mecz, innyMeczDruzyny.Termin.AddHours(3)));
            Assert.NotEqual(innyMeczDruzyny.Termin.AddHours(3), mecz.Termin);
        }

        [Fact]
        public void PrzelozMecz_SedziaGlownyMaJuzMeczWTymTygodniuRzucaWyjatek()
        {
            var liga = DaneTestowe.Liga(6);
            liga.GenerujTerminarz();
            var mecz = liga.Terminarz[1];
            var innyMeczSedziego = liga.Terminarz.Skip(2).First(m => m.SedziaGlowny.Equals(mecz.SedziaGlowny)
                && !m.CzyGra(mecz.Gospodarz) && !m.CzyGra(mecz.Przyjezdny));

            var ex = Assert.Throws<KolizjaTerminuException>(() => liga.PrzelozMecz(mecz, innyMeczSedziego.Termin.AddDays(2)));
            Assert.Contains("Sędzia", ex.Message);
        }

        [Fact]
        public void PrzelozMecz_ZwalniaStaryTerminIZajmujeNowy()
        {
            var liga = DaneTestowe.Liga(4);
            liga.GenerujTerminarz();
            var mecz = liga.Terminarz[0];
            var staryTermin = mecz.Termin;
            var nowyTermin = liga.Terminarz.Last().Termin.AddDays(7);

            liga.PrzelozMecz(mecz, nowyTermin);

            Assert.Contains(staryTermin, mecz.SedziaGlowny.Terminy);
            Assert.DoesNotContain(nowyTermin, mecz.SedziaGlowny.Terminy);
        }
    }
}

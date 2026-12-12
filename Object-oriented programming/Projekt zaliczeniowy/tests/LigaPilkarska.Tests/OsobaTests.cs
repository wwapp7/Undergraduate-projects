using LigaPilkarska;

namespace LigaPilkarska.Tests
{
    public class OsobaTests
    {
        static Pilkarz Pilkarz(DateTime dataUrodzenia)
        {
            return new Pilkarz("Jan", "Kowalski", dataUrodzenia, 9, Pozycja.SrodkowyNapastnik, "Klub", new List<string>());
        }

        [Theory]
        [InlineData(2026, 6, 14, 25)]
        [InlineData(2026, 6, 15, 26)]
        [InlineData(2026, 6, 16, 26)]
        [InlineData(2026, 1, 1, 25)]
        [InlineData(2026, 12, 31, 26)]
        public void Wiek_UwzgledniaCzyUrodzinyJuzBylyWDanymRoku(int rok, int miesiac, int dzien, int oczekiwanyWiek)
        {
            var pilkarz = Pilkarz(new DateTime(2000, 6, 15));

            Assert.Equal(oczekiwanyWiek, pilkarz.Wiek(new DateTime(rok, miesiac, dzien)));
        }

        [Fact]
        public void Wiek_UrodzonyDwudziestegoDziewiategoLutego()
        {
            var pilkarz = Pilkarz(new DateTime(2004, 2, 29));

            Assert.Equal(20, pilkarz.Wiek(new DateTime(2025, 2, 28)));
            Assert.Equal(21, pilkarz.Wiek(new DateTime(2025, 3, 1)));
        }

        [Fact]
        public void Equals_TeSameNazwiskoAleInneImie_ToRozneOsoby()
        {
            var a = new Pilkarz("Bernardo", "Silva", new DateTime(1994, 8, 10), 20, Pozycja.PomocnikOfensywny, "A", new List<string>());
            var b = new Pilkarz("David", "Silva", new DateTime(1986, 1, 8), 21, Pozycja.PomocnikOfensywny, "B", new List<string>());

            Assert.False(a.Equals(b));
        }

        [Fact]
        public void Equals_TeSameDane_ToTaSamaOsobaITenSamHashCode()
        {
            var a = Pilkarz(new DateTime(2000, 6, 15));
            var b = Pilkarz(new DateTime(2000, 6, 15));

            Assert.True(a.Equals(b));
            Assert.True(a.Equals((object)b));
            Assert.Equal(a.GetHashCode(), b.GetHashCode());
        }

        [Fact]
        public void KrotkieNazwisko_DzialaTakzeBezImienia()
        {
            var pilkarz = new Pilkarz("", "Pedri", new DateTime(2002, 11, 25), 8, Pozycja.SrodkowyPomocnik, "Barcelona", new List<string>());

            Assert.Equal("Pedri", pilkarz.KrotkieNazwisko);
        }

        [Fact]
        public void ToString_GolaZGryBezAsystyNieRzucaWyjatku()
        {
            var gol = new Gol(Pilkarz(new DateTime(2000, 1, 1)), null, 15, TypBramki.zGry);

            Assert.Equal("15' J. Kowalski", gol.ToString());
        }

        [Fact]
        public void ToString_MeczuMaCzytelnaDate()
        {
            var terminy = DaneTestowe.TerminyLigi(2);
            var mecz = new Mecz(DaneTestowe.Druzyna("A", terminy), DaneTestowe.Druzyna("B", terminy), new DateTime(2021, 1, 6, 18, 0, 0),
                new SedziaGlowny(), new List<SedziaBoczny> { new SedziaBoczny(), new SedziaBoczny() });

            Assert.Equal("06.01.2021 18:00: A - B", mecz.ToString());
        }
    }
}

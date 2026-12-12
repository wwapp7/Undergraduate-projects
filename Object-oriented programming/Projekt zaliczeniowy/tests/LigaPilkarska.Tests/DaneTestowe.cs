using LigaPilkarska;

namespace LigaPilkarska.Tests
{
    public static class DaneTestowe
    {
        public static readonly DateTime PierwszyTermin = new DateTime(2025, 1, 6, 18, 0, 0);

        public static List<DateTime> TerminyLigi(int liczbaDruzyn)
        {
            var terminy = new List<DateTime>();
            int kolejki = 2 * (liczbaDruzyn - 1);
            for (int k = 0; k < kolejki; k++)
            {
                for (int m = 0; m < liczbaDruzyn / 2; m++)
                {
                    terminy.Add(PierwszyTermin.AddDays(7 * k + m % 5).AddHours(m / 5 * 2));
                }
            }
            return terminy;
        }

        public static Druzyna Druzyna(string nazwa, List<DateTime> terminy)
        {
            var zawodnicy = new List<Pilkarz>
            {
                new Pilkarz("Bramkarz", nazwa, new DateTime(1990, 1, 1), 1, Pozycja.Bramkarz, nazwa, new List<string>())
            };
            for (int i = 2; i <= 11; i++)
            {
                zawodnicy.Add(new Pilkarz($"Zawodnik{i}", nazwa, new DateTime(1990, 1, i), i, Pozycja.SrodkowyPomocnik, nazwa, new List<string>()));
            }
            zawodnicy.Add(new Pilkarz("Rezerwowy", nazwa, new DateTime(1995, 1, 1), 12, Pozycja.SrodkowyNapastnik, nazwa, new List<string>()));
            zawodnicy.Add(new Pilkarz("RezerwowyBramkarz", nazwa, new DateTime(1995, 1, 2), 13, Pozycja.Bramkarz, nazwa, new List<string>()));

            var trener = new Trener("Trener", nazwa, new DateTime(1970, 1, 1), new List<string>(), nazwa);
            var stadion = new Stadion($"Stadion {nazwa}", nazwa, 10000, new List<DateTime>(terminy));
            return new Druzyna(nazwa, zawodnicy, trener, stadion, new List<DateTime>(terminy));
        }

        public static Liga Liga(int liczbaDruzyn)
        {
            var terminy = TerminyLigi(liczbaDruzyn);
            var druzyny = Enumerable.Range(1, liczbaDruzyn).Select(i => Druzyna($"Klub{i:00}", terminy)).ToList();

            int meczeWKolejce = liczbaDruzyn / 2;
            var glowni = new List<SedziaGlowny>();
            var boczni = new List<SedziaBoczny>();
            for (int s = 0; s < meczeWKolejce; s++)
            {
                var terminySedziego = terminy.Where((t, i) => i % meczeWKolejce == s).ToList();
                glowni.Add(new SedziaGlowny("Glowny", $"S{s}", new DateTime(1980, 1, 1), new List<DateTime>(terminySedziego)));
                boczni.Add(new SedziaBoczny("Boczny", $"A{s}", new DateTime(1980, 1, 1), new List<DateTime>(terminySedziego)));
                boczni.Add(new SedziaBoczny("Boczny", $"B{s}", new DateTime(1980, 1, 1), new List<DateTime>(terminySedziego)));
            }

            return new Liga(druzyny, glowni, boczni, terminy);
        }

        public static List<Pilkarz> Sklad(Druzyna druzyna)
        {
            return druzyna.Zawodnicy.Where(p => p.NumerKoszulki <= 11).ToList();
        }

        public static Pilkarz Numer(Druzyna druzyna, int numer)
        {
            return druzyna.Zawodnicy.Single(p => p.NumerKoszulki == numer);
        }

        public static Wynik Wynik(Mecz mecz, int gospodarz, int przyjezdny, List<Gol>? gole = null, List<Kartka>? kartki = null, List<Zmiana>? zmiany = null)
        {
            if (gole is null)
            {
                gole = new List<Gol>();
                for (int i = 0; i < gospodarz; i++)
                {
                    gole.Add(new Gol(Numer(mecz.Gospodarz, 10), Numer(mecz.Gospodarz, 8), 10 + i, TypBramki.zGry));
                }
                for (int i = 0; i < przyjezdny; i++)
                {
                    gole.Add(new Gol(Numer(mecz.Przyjezdny, 9), 50 + i, TypBramki.zGry));
                }
            }
            return new Wynik(mecz, new List<int> { gospodarz, przyjezdny }, gole, kartki ?? new List<Kartka>(), zmiany ?? new List<Zmiana>(),
                5000, Sklad(mecz.Gospodarz), Sklad(mecz.Przyjezdny));
        }
    }
}

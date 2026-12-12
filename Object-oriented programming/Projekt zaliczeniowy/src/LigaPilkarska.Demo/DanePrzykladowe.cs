using LigaPilkarska;

namespace LigaPilkarska.Demo
{
    public static class DanePrzykladowe
    {
        static readonly DateTime[] Terminy =
        {
            new DateTime(2021, 1, 6, 18, 0, 0), new DateTime(2021, 1, 7, 18, 0, 0),
            new DateTime(2021, 1, 13, 18, 0, 0), new DateTime(2021, 1, 14, 18, 0, 0),
            new DateTime(2021, 1, 20, 18, 0, 0), new DateTime(2021, 1, 21, 18, 0, 0),
            new DateTime(2021, 1, 27, 18, 0, 0), new DateTime(2021, 1, 28, 18, 0, 0),
            new DateTime(2021, 2, 3, 18, 0, 0), new DateTime(2021, 2, 4, 18, 0, 0),
            new DateTime(2021, 2, 10, 18, 0, 0), new DateTime(2021, 2, 11, 18, 0, 0)
        };

        static List<DateTime> WszystkieTerminy() => Terminy.ToList();
        static List<DateTime> Sroda() => Terminy.Where(t => t.DayOfWeek == DayOfWeek.Wednesday).ToList();
        static List<DateTime> Czwartek() => Terminy.Where(t => t.DayOfWeek == DayOfWeek.Thursday).ToList();

        public static Liga UtworzLige()
        {
            var real = UtworzDruzyne("Real Madryt", "Estadio Santiago Bernabeu", 80000,
                new Trener("Carlo", "Ancelotti", new DateTime(1959, 6, 10), new List<string>(), "Real Madryt"),
                new[]
                {
                    ("Iker", "Casillas", new DateTime(2000, 12, 11), 1, Pozycja.Bramkarz),
                    ("Sergio", "Ramos", new DateTime(2001, 10, 9), 2, Pozycja.SrodkowyObronca),
                    ("David", "Alaba", new DateTime(1999, 1, 1), 3, Pozycja.SrodkowyObronca),
                    ("Dani", "Carvajal", new DateTime(2002, 2, 20), 4, Pozycja.PrawyObronca),
                    ("Ferland", "Mendy", new DateTime(2003, 4, 30), 5, Pozycja.LewyObronca),
                    ("Fede", "Valverde", new DateTime(2004, 7, 16), 6, Pozycja.SrodkowyPomocnik),
                    ("Luka", "Modric", new DateTime(1990, 10, 11), 7, Pozycja.SrodkowyPomocnik),
                    ("Jude", "Bellingham", new DateTime(2004, 8, 7), 8, Pozycja.SrodkowyPomocnik),
                    ("Vinicius", "Junior", new DateTime(2003, 12, 1), 9, Pozycja.LewySkrzydlowy),
                    ("Karim", "Benzema", new DateTime(1995, 1, 19), 10, Pozycja.SrodkowyNapastnik),
                    ("Rodrygo", "Goes", new DateTime(2003, 9, 11), 11, Pozycja.PrawySkrzydlowy),
                    ("Andriy", "Lunin", new DateTime(1999, 2, 11), 12, Pozycja.Bramkarz),
                    ("Brahim", "Diaz", new DateTime(1999, 8, 3), 14, Pozycja.PomocnikOfensywny),
                    ("Antonio", "Rudiger", new DateTime(1993, 3, 3), 15, Pozycja.SrodkowyObronca)
                });

            var barcelona = UtworzDruzyne("Barcelona", "Camp Nou", 79000,
                new Trener("Xavi", "Hernandez", new DateTime(1980, 1, 25), new List<string>(), "Barcelona"),
                new[]
                {
                    ("Marc Andre", "Ter Stegen", new DateTime(2001, 1, 11), 1, Pozycja.Bramkarz),
                    ("Gerard", "Pique", new DateTime(1998, 5, 9), 2, Pozycja.SrodkowyObronca),
                    ("Carles", "Puyol", new DateTime(1990, 10, 19), 3, Pozycja.SrodkowyObronca),
                    ("Dani", "Alves", new DateTime(1989, 3, 20), 4, Pozycja.PrawyObronca),
                    ("Sergi", "Roberto", new DateTime(2003, 7, 30), 5, Pozycja.LewyObronca),
                    ("Frenkie", "de Jong", new DateTime(2004, 8, 20), 6, Pozycja.SrodkowyPomocnik),
                    ("Ilkay", "Gundogan", new DateTime(1996, 11, 11), 7, Pozycja.SrodkowyPomocnik),
                    ("Andres", "Iniesta", new DateTime(1988, 12, 1), 8, Pozycja.SrodkowyPomocnik),
                    ("Ansu", "Fati", new DateTime(2005, 10, 17), 9, Pozycja.LewySkrzydlowy),
                    ("Robert", "Lewandowski", new DateTime(1995, 6, 16), 10, Pozycja.SrodkowyNapastnik),
                    ("Lionel", "Messi", new DateTime(1996, 9, 4), 11, Pozycja.PrawySkrzydlowy),
                    ("Inaki", "Pena", new DateTime(1999, 3, 2), 13, Pozycja.Bramkarz),
                    ("Pedri", "Gonzalez", new DateTime(2002, 11, 25), 16, Pozycja.SrodkowyPomocnik),
                    ("Pablo", "Gavi", new DateTime(2004, 8, 5), 17, Pozycja.SrodkowyPomocnik)
                });

            var bayern = UtworzDruzyne("Bayern Monachium", "Allianz Arena", 70000,
                new Trener("Thomas", "Tuchel", new DateTime(1973, 8, 29), new List<string>(), "Bayern Monachium"),
                new[]
                {
                    ("Manuel", "Neuer", new DateTime(2000, 1, 11), 1, Pozycja.Bramkarz),
                    ("Jerome", "Boateng", new DateTime(1995, 5, 9), 2, Pozycja.SrodkowyObronca),
                    ("Niklas", "Sule", new DateTime(1992, 10, 19), 3, Pozycja.SrodkowyObronca),
                    ("Raphael", "Guerreiro", new DateTime(1999, 3, 20), 4, Pozycja.PrawyObronca),
                    ("Alphonso", "Davies", new DateTime(2003, 7, 30), 5, Pozycja.LewyObronca),
                    ("Joshua", "Kimmich", new DateTime(2005, 8, 20), 6, Pozycja.SrodkowyPomocnik),
                    ("Leon", "Goretzka", new DateTime(1997, 11, 11), 7, Pozycja.SrodkowyPomocnik),
                    ("Thomas", "Muller", new DateTime(1987, 12, 1), 8, Pozycja.PomocnikOfensywny),
                    ("Jamal", "Musiala", new DateTime(2006, 10, 17), 9, Pozycja.LewySkrzydlowy),
                    ("Harry", "Kane", new DateTime(1994, 6, 16), 10, Pozycja.SrodkowyNapastnik),
                    ("Leroy", "Sane", new DateTime(1999, 9, 4), 11, Pozycja.PrawySkrzydlowy),
                    ("Sven", "Ulreich", new DateTime(1988, 8, 3), 12, Pozycja.Bramkarz),
                    ("Kingsley", "Coman", new DateTime(1996, 6, 13), 13, Pozycja.PrawySkrzydlowy),
                    ("Serge", "Gnabry", new DateTime(1995, 7, 14), 14, Pozycja.LewySkrzydlowy)
                });

            var city = UtworzDruzyne("Manchester City", "Etihad Stadium", 77000,
                new Trener("Pep", "Guardiola", new DateTime(1971, 1, 18), new List<string>(), "Manchester City"),
                new[]
                {
                    ("Stefan", "Ortega", new DateTime(1995, 1, 11), 1, Pozycja.Bramkarz),
                    ("Ruben", "Dias", new DateTime(1999, 5, 9), 2, Pozycja.SrodkowyObronca),
                    ("John", "Stones", new DateTime(1991, 10, 19), 3, Pozycja.SrodkowyObronca),
                    ("Nathan", "Ake", new DateTime(2000, 3, 20), 4, Pozycja.PrawyObronca),
                    ("Kyle", "Walker", new DateTime(2001, 7, 30), 5, Pozycja.LewyObronca),
                    ("Matheus", "Nunes", new DateTime(2002, 8, 20), 6, Pozycja.SrodkowyPomocnik),
                    ("Kevin", "de Bruyne", new DateTime(1997, 11, 11), 7, Pozycja.SrodkowyPomocnik),
                    ("Bernardo", "Silva", new DateTime(1989, 12, 1), 8, Pozycja.PomocnikOfensywny),
                    ("Phil", "Foden", new DateTime(2002, 10, 17), 9, Pozycja.LewySkrzydlowy),
                    ("Erling", "Haaland", new DateTime(1991, 6, 16), 10, Pozycja.SrodkowyNapastnik),
                    ("Jack", "Grealish", new DateTime(1998, 9, 4), 11, Pozycja.PrawySkrzydlowy),
                    ("Ederson", "Moraes", new DateTime(1993, 8, 17), 12, Pozycja.Bramkarz),
                    ("Rodri", "Hernandez", new DateTime(1996, 6, 22), 16, Pozycja.PomocnikDefensywny),
                    ("Jeremy", "Doku", new DateTime(2002, 5, 27), 17, Pozycja.LewySkrzydlowy)
                });

            var sedziowieGlowni = new List<SedziaGlowny>
            {
                new SedziaGlowny("Szymon", "Marciniak", new DateTime(1981, 1, 7), Sroda()),
                new SedziaGlowny("Kevin", "Ortega", new DateTime(1992, 3, 5), Czwartek())
            };

            var sedziowieBoczni = new List<SedziaBoczny>
            {
                new SedziaBoczny("Adam", "Nowak", new DateTime(1986, 12, 19), Sroda()),
                new SedziaBoczny("Jan", "Kowalski", new DateTime(1991, 5, 19), Sroda()),
                new SedziaBoczny("Piotr", "Kowal", new DateTime(1997, 1, 5), Czwartek()),
                new SedziaBoczny("Marek", "Wisniewski", new DateTime(1984, 4, 27), Czwartek())
            };

            return new Liga(new List<Druzyna> { real, barcelona, bayern, city }, sedziowieGlowni, sedziowieBoczni, WszystkieTerminy());
        }

        static Druzyna UtworzDruzyne(string nazwa, string nazwaStadionu, int pojemnosc, Trener trener,
            (string Imie, string Nazwisko, DateTime DataUrodzenia, int Numer, Pozycja Pozycja)[] zawodnicy)
        {
            var pilkarze = zawodnicy
                .Select(z => new Pilkarz(z.Imie, z.Nazwisko, z.DataUrodzenia, z.Numer, z.Pozycja, nazwa, new List<string>()))
                .ToList();
            var stadion = new Stadion(nazwaStadionu, nazwa, pojemnosc, WszystkieTerminy());
            return new Druzyna(nazwa, pilkarze, trener, stadion, WszystkieTerminy());
        }

        public static Wynik ZagrajMecz(Mecz mecz, int bramkiGospodarza, int bramkiPrzyjezdnego, int widzowie)
        {
            var gole = new List<Gol>();
            var kartki = new List<Kartka>();
            var zmiany = new List<Zmiana>();

            var skladGospodarza = Sklad(mecz.Gospodarz);
            var skladPrzyjezdnego = Sklad(mecz.Przyjezdny);

            ZdarzeniaDruzyny(mecz.Gospodarz, bramkiGospodarza, new[] { 12, 34, 51, 67, 78, 88 }, 40, gole, kartki, zmiany);
            ZdarzeniaDruzyny(mecz.Przyjezdny, bramkiPrzyjezdnego, new[] { 18, 41, 59, 73, 84, 90 }, 55, gole, kartki, zmiany);

            return new Wynik(mecz, new List<int> { bramkiGospodarza, bramkiPrzyjezdnego }, gole, kartki, zmiany, widzowie,
                skladGospodarza, skladPrzyjezdnego);
        }

        static List<Pilkarz> Sklad(Druzyna druzyna)
        {
            return druzyna.Zawodnicy.Where(p => p.NumerKoszulki <= 11).OrderBy(p => p.NumerKoszulki).ToList();
        }

        static Pilkarz Numer(Druzyna druzyna, int numer)
        {
            return druzyna.Zawodnicy.First(p => p.NumerKoszulki == numer);
        }

        static void ZdarzeniaDruzyny(Druzyna druzyna, int bramki, int[] minuty, int minutaKartki,
            List<Gol> gole, List<Kartka> kartki, List<Zmiana> zmiany)
        {
            int[] napastnicy = { 9, 10, 11 };
            int[] pomocnicy = { 6, 8 };

            for (int i = 0; i < bramki; i++)
            {
                var strzelec = Numer(druzyna, napastnicy[i % napastnicy.Length]);
                if (i == 1)
                {
                    gole.Add(new Gol(strzelec, minuty[i], TypBramki.Karny));
                }
                else
                {
                    gole.Add(new Gol(strzelec, Numer(druzyna, pomocnicy[i % pomocnicy.Length]), minuty[i], TypBramki.zGry));
                }
            }

            kartki.Add(new Kartka(Numer(druzyna, 4), minutaKartki, TypKartki.zolta));

            var rezerwowy = druzyna.Zawodnicy.First(p => p.NumerKoszulki > 11 && p.Rola != Pozycja.Bramkarz);
            zmiany.Add(new Zmiana(Numer(druzyna, 7), rezerwowy, 60));
        }
    }
}

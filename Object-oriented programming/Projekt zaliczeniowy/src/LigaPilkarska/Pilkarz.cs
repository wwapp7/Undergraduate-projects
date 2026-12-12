namespace LigaPilkarska
{
    public enum Pozycja
    {
        Bramkarz,
        PrawyObronca,
        CofnietyPrawySkrzydlowy,
        LewyObronca,
        CofnietyLewySkrzydlowy,
        SrodkowyObronca,
        PomocnikDefensywny,
        SrodkowyPomocnik,
        PomocnikOfensywny,
        PrawyPomocnik,
        LewyPomocnik,
        PrawySkrzydlowy,
        LewySkrzydlowy,
        SrodkowyNapastnik,
        CofnietyNapastnik
    }

    public class Pilkarz : Osoba
    {
        public int LiczbaGoli { get; set; }
        public int LiczbaAsyst { get; set; }
        public int LiczbaCzystychKont { get; set; }
        public int LiczbaCzerwonychKartek { get; set; }
        public int LiczbaZoltychKartek { get; set; }
        public int NumerKoszulki { get; set; }
        public Pozycja Rola { get; set; }
        public string Druzyna { get; set; } = "";
        public List<string> HistoriaKlubow { get; set; } = new List<string>();

        public Pilkarz()
        {
        }

        public Pilkarz(string imie, string nazwisko, DateTime dataUrodzenia, int numerKoszulki, Pozycja rola, string druzyna, List<string> historiaKlubow)
            : base(imie, nazwisko, dataUrodzenia)
        {
            NumerKoszulki = numerKoszulki;
            Rola = rola;
            Druzyna = druzyna;
            HistoriaKlubow = historiaKlubow;
        }

        public void ZmienNumer(int numer)
        {
            NumerKoszulki = numer;
        }

        public void ZmienPozycje(Pozycja pozycja)
        {
            Rola = pozycja;
        }

        public void ZmienDruzyne(string druzyna)
        {
            HistoriaKlubow.Add(Druzyna);
            Druzyna = druzyna;
        }

        public void ZerujStatystyki()
        {
            LiczbaGoli = 0;
            LiczbaAsyst = 0;
            LiczbaCzystychKont = 0;
            LiczbaCzerwonychKartek = 0;
            LiczbaZoltychKartek = 0;
        }

        public override string ToString()
        {
            return $"{Imie} {Nazwisko} (nr {NumerKoszulki}) {Rola} {Wiek()} lat";
        }
    }
}

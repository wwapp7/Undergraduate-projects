namespace LigaPilkarska
{
    public class SedziaGlowny : Osoba
    {
        public List<DateTime> Terminy { get; set; } = new List<DateTime>();
        public int DaneCzerwoneKartki { get; set; }
        public int DaneZolteKartki { get; set; }

        public SedziaGlowny()
        {
        }

        public SedziaGlowny(string imie, string nazwisko, DateTime dataUrodzenia, List<DateTime> terminy)
            : base(imie, nazwisko, dataUrodzenia)
        {
            Terminy = terminy;
        }

        public override string ToString()
        {
            return $"Sędzia główny: {Imie} {Nazwisko}";
        }
    }
}

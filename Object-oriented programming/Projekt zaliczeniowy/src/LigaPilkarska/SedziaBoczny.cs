namespace LigaPilkarska
{
    public class SedziaBoczny : Osoba
    {
        public List<DateTime> Terminy { get; set; } = new List<DateTime>();

        public SedziaBoczny()
        {
        }

        public SedziaBoczny(string imie, string nazwisko, DateTime dataUrodzenia, List<DateTime> terminy)
            : base(imie, nazwisko, dataUrodzenia)
        {
            Terminy = terminy;
        }

        public override string ToString()
        {
            return $"{Imie} {Nazwisko}";
        }
    }
}

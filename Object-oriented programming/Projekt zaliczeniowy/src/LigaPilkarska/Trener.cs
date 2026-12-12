namespace LigaPilkarska
{
    public class Trener : Osoba
    {
        public List<string> HistoriaTrenowania { get; set; } = new List<string>();
        public string Druzyna { get; set; } = "";

        public Trener()
        {
        }

        public Trener(string imie, string nazwisko, DateTime dataUrodzenia, List<string> historiaTrenowania, string druzyna)
            : base(imie, nazwisko, dataUrodzenia)
        {
            HistoriaTrenowania = historiaTrenowania;
            Druzyna = druzyna;
        }

        public void ZmianaDruzyny(string druzyna)
        {
            HistoriaTrenowania.Add(Druzyna);
            Druzyna = druzyna;
        }

        public override string ToString()
        {
            return $"{Imie} {Nazwisko} ({Wiek()} lat)";
        }
    }
}

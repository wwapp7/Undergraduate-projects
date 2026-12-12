namespace LigaPilkarska
{
    public class Stadion
    {
        public string Nazwa { get; set; } = "";
        public string Druzyna { get; set; } = "";
        public int Pojemnosc { get; set; }
        public List<DateTime> Terminy { get; set; } = new List<DateTime>();

        public Stadion()
        {
        }

        public Stadion(string nazwa, string druzyna, int pojemnosc, List<DateTime> terminy)
        {
            Nazwa = nazwa;
            Druzyna = druzyna;
            Pojemnosc = pojemnosc;
            Terminy = terminy;
        }

        public override string ToString()
        {
            return $"{Nazwa} ({Druzyna})";
        }
    }
}

namespace LigaPilkarska
{
    public enum TypKartki
    {
        czerwona,
        zolta
    }

    public class Kartka
    {
        public int Minuta { get; set; }
        public Pilkarz Zawodnik { get; set; } = new Pilkarz();
        public TypKartki Kolor { get; set; }

        public Kartka()
        {
        }

        public Kartka(Pilkarz zawodnik, int minuta, TypKartki kolor)
        {
            Zawodnik = zawodnik;
            Minuta = minuta;
            Kolor = kolor;
        }

        public override string ToString()
        {
            string kolor = Kolor == TypKartki.czerwona ? "czerwona kartka" : "żółta kartka";
            return $"{Minuta}' {Zawodnik.KrotkieNazwisko} – {kolor}";
        }
    }
}

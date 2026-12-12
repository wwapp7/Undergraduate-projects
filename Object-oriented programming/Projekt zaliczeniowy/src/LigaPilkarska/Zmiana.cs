namespace LigaPilkarska
{
    public class Zmiana
    {
        public int Minuta { get; set; }
        public Pilkarz Schodzacy { get; set; } = new Pilkarz();
        public Pilkarz Wchodzacy { get; set; } = new Pilkarz();

        public Zmiana()
        {
        }

        public Zmiana(Pilkarz schodzacy, Pilkarz wchodzacy, int minuta)
        {
            Schodzacy = schodzacy;
            Wchodzacy = wchodzacy;
            Minuta = minuta;
        }

        public override string ToString()
        {
            return $"{Minuta}' {Wchodzacy.KrotkieNazwisko} za {Schodzacy.KrotkieNazwisko}";
        }
    }
}

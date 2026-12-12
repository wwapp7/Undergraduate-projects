namespace LigaPilkarska
{
    public enum TypBramki
    {
        zGry,
        Karny
    }

    public class Gol
    {
        public int Minuta { get; set; }
        public Pilkarz Strzelec { get; set; } = new Pilkarz();
        public Pilkarz? Asystujacy { get; set; }
        public TypBramki Typ { get; set; }

        public Gol()
        {
        }

        public Gol(Pilkarz strzelec, int minuta, TypBramki typ)
        {
            Strzelec = strzelec;
            Minuta = minuta;
            Typ = typ;
        }

        public Gol(Pilkarz strzelec, Pilkarz? asystujacy, int minuta, TypBramki typ)
        {
            Strzelec = strzelec;
            Asystujacy = asystujacy;
            Minuta = minuta;
            Typ = typ;
        }

        public override string ToString()
        {
            if (Typ == TypBramki.Karny)
            {
                return $"{Minuta}' {Strzelec.KrotkieNazwisko} (karny)";
            }
            if (Asystujacy is null)
            {
                return $"{Minuta}' {Strzelec.KrotkieNazwisko}";
            }
            return $"{Minuta}' {Strzelec.KrotkieNazwisko}, asysta: {Asystujacy.KrotkieNazwisko}";
        }
    }
}

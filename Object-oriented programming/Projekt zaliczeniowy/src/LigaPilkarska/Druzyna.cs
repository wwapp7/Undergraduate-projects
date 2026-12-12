using System.Text;

namespace LigaPilkarska
{
    public class Druzyna : IComparable<Druzyna>
    {
        public int GoleStracone { get; set; }
        public int GoleStrzelone { get; set; }
        public int Punkty { get; set; }
        public int LiczbaRozegranychMeczow { get; set; }
        public string Nazwa { get; set; } = "";
        public List<Pilkarz> Zawodnicy { get; set; } = new List<Pilkarz>();
        public Trener? Trener { get; set; }
        public Stadion Stadion { get; set; } = new Stadion();
        public List<DateTime> Terminarz { get; set; } = new List<DateTime>();

        public int BilansBramek => GoleStrzelone - GoleStracone;

        public Druzyna()
        {
        }

        public Druzyna(string nazwa, List<Pilkarz> zawodnicy, Trener trener, Stadion stadion, List<DateTime> terminarz)
        {
            Nazwa = nazwa;
            Zawodnicy = zawodnicy;
            Trener = trener;
            Stadion = stadion;
            Terminarz = terminarz;
        }

        public void ZmienTrenera(Trener trener)
        {
            Trener = trener;
        }

        public void DodajZawodnika(Pilkarz pilkarz)
        {
            if (Zawodnicy.Contains(pilkarz))
            {
                throw new ArgumentException($"{pilkarz.Imie} {pilkarz.Nazwisko} jest już w drużynie {Nazwa}.");
            }
            Zawodnicy.Add(pilkarz);
        }

        public void UsunZawodnika(Pilkarz pilkarz)
        {
            if (!Zawodnicy.Remove(pilkarz))
            {
                throw new BrakTakiejOsobyNaLiscieException("Nie ma takiego piłkarza w tej drużynie.");
            }
        }

        public void ZerujStatystyki()
        {
            GoleStracone = 0;
            GoleStrzelone = 0;
            Punkty = 0;
            LiczbaRozegranychMeczow = 0;
            foreach (var pilkarz in Zawodnicy)
            {
                pilkarz.ZerujStatystyki();
            }
        }

        public string WypiszDruzyne()
        {
            StringBuilder sb = new StringBuilder();
            sb.AppendLine(Nazwa);
            sb.AppendLine($"Trener: {Trener}");
            sb.AppendLine($"Stadion: {Stadion.Nazwa} ({Stadion.Pojemnosc} miejsc)");
            sb.AppendLine("Zawodnicy:");
            foreach (var pilkarz in Zawodnicy.OrderBy(p => p.NumerKoszulki))
            {
                sb.AppendLine(pilkarz.ToString());
            }
            return sb.ToString();
        }

        public override string ToString()
        {
            return Nazwa;
        }

        public int CompareTo(Druzyna? other)
        {
            if (other is null)
            {
                return 1;
            }
            int cmp = Punkty.CompareTo(other.Punkty);
            if (cmp != 0)
            {
                return cmp;
            }
            cmp = BilansBramek.CompareTo(other.BilansBramek);
            if (cmp != 0)
            {
                return cmp;
            }
            return GoleStrzelone.CompareTo(other.GoleStrzelone);
        }
    }
}

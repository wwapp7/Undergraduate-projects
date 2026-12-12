using System.Globalization;
using System.Text;

namespace LigaPilkarska
{
    public class Mecz
    {
        List<SedziaBoczny> sedziowieBoczni = new List<SedziaBoczny>();

        public static int Licznik { get; set; } = 1;

        public int Id { get; set; }
        public DateTime Termin { get; set; }
        public Druzyna Gospodarz { get; set; } = new Druzyna();
        public Druzyna Przyjezdny { get; set; } = new Druzyna();
        public SedziaGlowny SedziaGlowny { get; set; } = new SedziaGlowny();
        public List<SedziaBoczny> SedziowieBoczni
        {
            get => sedziowieBoczni;
            set
            {
                if (value.Count != 2)
                {
                    throw new NieprawidlowaLiczbaSedziowBocznychException("W meczu musi uczestniczyć dwóch sędziów bocznych.");
                }
                sedziowieBoczni = value;
            }
        }
        public Stadion Stadion { get; set; } = new Stadion();

        public Mecz()
        {
        }

        public Mecz(Druzyna gospodarz, Druzyna przyjezdny, DateTime termin, SedziaGlowny sedziaGlowny, List<SedziaBoczny> sedziowieBoczni)
        {
            if (gospodarz.Nazwa == przyjezdny.Nazwa)
            {
                throw new ArgumentException("Drużyna nie może grać sama ze sobą.");
            }

            SedziowieBoczni = new List<SedziaBoczny>(sedziowieBoczni);
            Id = Licznik++;
            Gospodarz = gospodarz;
            Przyjezdny = przyjezdny;
            Termin = termin;
            SedziaGlowny = sedziaGlowny;
            Stadion = gospodarz.Stadion;

            ZajmijTermin(termin);
        }

        internal void ZajmijTermin(DateTime termin)
        {
            Gospodarz.Terminarz.Remove(termin);
            Przyjezdny.Terminarz.Remove(termin);
            SedziaGlowny.Terminy.Remove(termin);
            foreach (var sedzia in SedziowieBoczni)
            {
                sedzia.Terminy.Remove(termin);
            }
            Stadion.Terminy.Remove(termin);
        }

        internal void ZwolnijTermin(DateTime termin)
        {
            DodajJesliBrak(Gospodarz.Terminarz, termin);
            DodajJesliBrak(Przyjezdny.Terminarz, termin);
            DodajJesliBrak(SedziaGlowny.Terminy, termin);
            foreach (var sedzia in SedziowieBoczni)
            {
                DodajJesliBrak(sedzia.Terminy, termin);
            }
            DodajJesliBrak(Stadion.Terminy, termin);
        }

        static void DodajJesliBrak(List<DateTime> lista, DateTime termin)
        {
            if (!lista.Contains(termin))
            {
                lista.Add(termin);
                lista.Sort();
            }
        }

        public bool CzyGra(Druzyna druzyna)
        {
            return Gospodarz.Nazwa == druzyna.Nazwa || Przyjezdny.Nazwa == druzyna.Nazwa;
        }

        public string RaportMeczowy()
        {
            StringBuilder sb = new StringBuilder();
            sb.AppendLine($"{Gospodarz} - {Przyjezdny}");
            sb.AppendLine($"{FormatTerminu(Termin)}, {Stadion}");
            sb.AppendLine(SedziaGlowny.ToString());
            sb.Append($"Sędziowie boczni: {string.Join(", ", SedziowieBoczni)}");
            return sb.ToString();
        }

        public override string ToString()
        {
            return $"{FormatTerminu(Termin)}: {Gospodarz} - {Przyjezdny}";
        }

        public static string FormatTerminu(DateTime termin)
        {
            return termin.ToString("dd.MM.yyyy HH:mm", CultureInfo.InvariantCulture);
        }
    }
}

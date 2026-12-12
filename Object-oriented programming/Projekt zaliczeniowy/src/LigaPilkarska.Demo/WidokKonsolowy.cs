using LigaPilkarska;

namespace LigaPilkarska.Demo
{
    public static class WidokKonsolowy
    {
        public static void Tabela(Liga liga)
        {
            var wiersze = liga.Tabela.Select((d, i) => new object[]
            {
                i + 1, d.Nazwa, d.LiczbaRozegranychMeczow, d.Punkty, d.GoleStrzelone, d.GoleStracone, d.BilansBramek
            });
            Wypisz("Tabela", new[] { "Poz.", "Drużyna", "Mecze", "Punkty", "Bramki zdobyte", "Bramki stracone", "Bilans" }, wiersze);
        }

        public static void Klasyfikacja(Liga liga, RodzajKlasyfikacji rodzaj)
        {
            var wiersze = liga.Klasyfikacja(rodzaj).Select(w => new object[]
            {
                w.Pozycja, w.Pilkarz.KrotkieNazwisko, w.Pilkarz.Druzyna, w.Liczba
            });
            Wypisz($"Klasyfikacja: {Nazwa(rodzaj)}", new[] { "Poz.", "Piłkarz", "Drużyna", "Liczba" }, wiersze);
        }

        static string Nazwa(RodzajKlasyfikacji rodzaj)
        {
            return rodzaj switch
            {
                RodzajKlasyfikacji.Bramki => "bramki",
                RodzajKlasyfikacji.Asysty => "asysty",
                RodzajKlasyfikacji.ZolteKartki => "żółte kartki",
                RodzajKlasyfikacji.CzerwoneKartki => "czerwone kartki",
                _ => "czyste konta"
            };
        }

        public static void Terminarz(Liga liga)
        {
            var wiersze = liga.Terminarz.Select(m => new object[]
            {
                Mecz.FormatTerminu(m.Termin), m.Gospodarz.Nazwa, m.Przyjezdny.Nazwa, m.Stadion.Nazwa, $"{m.SedziaGlowny.Imie} {m.SedziaGlowny.Nazwisko}"
            });
            Wypisz("Terminarz", new[] { "Termin", "Gospodarz", "Przyjezdny", "Stadion", "Sędzia" }, wiersze);
        }

        public static void Wyniki(Liga liga)
        {
            Console.WriteLine("Wyniki");
            foreach (var wynik in liga.Wyniki)
            {
                Console.WriteLine(wynik.DokladniejszyWynik());
            }
        }

        static void Wypisz(string tytul, string[] naglowki, IEnumerable<object[]> dane)
        {
            var wiersze = dane.Select(w => w.Select(k => k?.ToString() ?? "").ToArray()).ToList();
            var szerokosci = naglowki
                .Select((n, i) => Math.Max(n.Length, wiersze.Count == 0 ? 0 : wiersze.Max(w => w[i].Length)))
                .ToArray();
            string linia = "+" + string.Join("+", szerokosci.Select(s => new string('-', s + 2))) + "+";

            Console.WriteLine(tytul);
            Console.WriteLine(linia);
            Console.WriteLine(Wiersz(naglowki, szerokosci));
            Console.WriteLine(linia);
            foreach (var wiersz in wiersze)
            {
                Console.WriteLine(Wiersz(wiersz, szerokosci));
            }
            if (wiersze.Count == 0)
            {
                Console.WriteLine("(brak danych)");
            }
            Console.WriteLine(linia);
            Console.WriteLine();
        }

        static string Wiersz(string[] komorki, int[] szerokosci)
        {
            return "| " + string.Join(" | ", komorki.Select((k, i) => k.PadRight(szerokosci[i]))) + " |";
        }
    }
}

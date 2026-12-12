using System.Globalization;
using System.Xml.Serialization;

namespace LigaPilkarska
{
    public enum RodzajKlasyfikacji
    {
        Bramki,
        Asysty,
        ZolteKartki,
        CzerwoneKartki,
        CzysteKonta
    }

    public record WierszKlasyfikacji(int Pozycja, Pilkarz Pilkarz, int Liczba);

    public class Liga
    {
        List<Druzyna> zespoly = new List<Druzyna>();
        List<SedziaGlowny> sedziowieGlowni = new List<SedziaGlowny>();
        List<SedziaBoczny> sedziowieBoczni = new List<SedziaBoczny>();
        List<DateTime> terminyMeczy = new List<DateTime>();

        public int LiczbaZespolowSpadajacych { get; set; }
        public List<Mecz> Terminarz { get; set; } = new List<Mecz>();
        public List<Wynik> Wyniki { get; set; } = new List<Wynik>();

        [XmlIgnore]
        public List<Druzyna> Tabela => zespoly
            .OrderByDescending(d => d.Punkty)
            .ThenByDescending(d => d.BilansBramek)
            .ThenByDescending(d => d.GoleStrzelone)
            .ThenBy(d => d.Nazwa, StringComparer.CurrentCulture)
            .ToList();

        public List<Druzyna> Zespoly
        {
            get => zespoly;
            set
            {
                if (value.Count < 2 || value.Count % 2 != 0)
                {
                    throw new BlednaLiczbaZespolowException("Liczba zespołów w lidze musi być parzysta (co najmniej 2).");
                }
                if (value.Select(d => d.Nazwa).Distinct().Count() != value.Count)
                {
                    throw new BlednaLiczbaZespolowException("Nazwy zespołów w lidze muszą być różne.");
                }
                zespoly = new List<Druzyna>(value);
            }
        }

        public List<SedziaGlowny> SedziowieGlowni
        {
            get => sedziowieGlowni;
            set
            {
                foreach (var sedzia in value)
                {
                    var terminy = sedzia.Terminy.OrderBy(t => t).ToList();
                    for (int i = 1; i < terminy.Count; i++)
                    {
                        if (TenSamTydzien(terminy[i - 1], terminy[i]))
                        {
                            throw new NieprawidlowyTerminarzSedziegoException($"Sędzia {sedzia.Imie} {sedzia.Nazwisko} może sędziować tylko jeden mecz w tygodniu.");
                        }
                    }
                }

                foreach (var grupa in terminyMeczy.GroupBy(t => t))
                {
                    if (value.Count(s => s.Terminy.Contains(grupa.Key)) < grupa.Count())
                    {
                        throw new BrakPotrzebnychTerminowException($"Na mecz {Mecz.FormatTerminu(grupa.Key)} nie będzie dostępnego sędziego głównego.");
                    }
                }
                sedziowieGlowni = new List<SedziaGlowny>(value);
            }
        }

        public List<SedziaBoczny> SedziowieBoczni
        {
            get => sedziowieBoczni;
            set
            {
                foreach (var grupa in terminyMeczy.GroupBy(t => t))
                {
                    if (value.Count(s => s.Terminy.Contains(grupa.Key)) < 2 * grupa.Count())
                    {
                        throw new BrakPotrzebnychTerminowException($"Na mecz {Mecz.FormatTerminu(grupa.Key)} nie będzie dostępnych 2 sędziów bocznych.");
                    }
                }
                sedziowieBoczni = new List<SedziaBoczny>(value);
            }
        }

        public List<DateTime> TerminyMeczy
        {
            get => terminyMeczy;
            set
            {
                int n = zespoly.Count;
                var terminy = value.OrderBy(t => t).ToList();
                if (n < 2)
                {
                    throw new BlednaLiczbaZespolowException("Najpierw trzeba dodać zespoły do ligi.");
                }
                if (terminy.Count != n * (n - 1))
                {
                    throw new BrakPotrzebnychTerminowException($"Liga {n} zespołów potrzebuje dokładnie {n * (n - 1)} terminów meczów, a podano {terminy.Count}.");
                }

                int meczeWKolejce = n / 2;
                for (int i = 0; i < terminy.Count; i += meczeWKolejce)
                {
                    for (int j = 1; j < meczeWKolejce; j++)
                    {
                        if (!TenSamTydzien(terminy[i], terminy[i + j]))
                        {
                            throw new BrakPotrzebnychTerminowException("Wszystkie mecze jednej kolejki muszą odbyć się w tym samym tygodniu.");
                        }
                    }
                    if (i > 0 && TenSamTydzien(terminy[i - 1], terminy[i]))
                    {
                        throw new BrakPotrzebnychTerminowException("Dwie kolejki nie mogą odbyć się w tym samym tygodniu.");
                    }
                }
                terminyMeczy = terminy;
            }
        }

        public Liga()
        {
        }

        public Liga(List<Druzyna> zespoly, List<SedziaGlowny> sedziowieGlowni, List<SedziaBoczny> sedziowieBoczni, List<DateTime> terminyMeczy)
        {
            Zespoly = zespoly;
            TerminyMeczy = terminyMeczy;
            SedziowieGlowni = sedziowieGlowni;
            SedziowieBoczni = sedziowieBoczni;

            LiczbaZespolowSpadajacych = (int)Math.Ceiling(this.zespoly.Count / 10.0);
            Aktualizuj();
        }

        public static bool TenSamTydzien(DateTime data1, DateTime data2)
        {
            return ISOWeek.GetYear(data1) == ISOWeek.GetYear(data2)
                && ISOWeek.GetWeekOfYear(data1) == ISOWeek.GetWeekOfYear(data2);
        }

        public void GenerujTerminarz()
        {
            int n = zespoly.Count;
            if (n < 2 || n % 2 != 0)
            {
                throw new BlednaLiczbaZespolowException("Liczba zespołów w lidze musi być parzysta (co najmniej 2).");
            }
            if (Terminarz.Count > 0 || Wyniki.Count > 0)
            {
                throw new InvalidOperationException("Terminarz tego sezonu został już wygenerowany.");
            }

            var terminy = terminyMeczy.OrderBy(t => t).ToList();
            if (terminy.Count != n * (n - 1))
            {
                throw new BrakPotrzebnychTerminowException($"Liga {n} zespołów potrzebuje dokładnie {n * (n - 1)} terminów meczów.");
            }

            var kolejki = UlozKolejki(zespoly.OrderBy(d => d.Nazwa, StringComparer.CurrentCulture).ToList());
            var zajeci = new HashSet<(Osoba, DateTime)>();
            var plan = new List<(Druzyna Gospodarz, Druzyna Przyjezdny, DateTime Termin, SedziaGlowny Sedzia, List<SedziaBoczny> Boczni)>();
            int indeks = 0;

            foreach (var kolejka in kolejki)
            {
                foreach (var (gospodarz, przyjezdny) in kolejka)
                {
                    var termin = terminy[indeks++];

                    var sedzia = sedziowieGlowni.FirstOrDefault(s => s.Terminy.Contains(termin) && !zajeci.Contains((s, termin)))
                        ?? throw new BrakPotrzebnychTerminowException($"Na mecz {Mecz.FormatTerminu(termin)} nie ma wolnego sędziego głównego.");
                    zajeci.Add((sedzia, termin));

                    var boczni = sedziowieBoczni.Where(s => s.Terminy.Contains(termin) && !zajeci.Contains((s, termin))).Take(2).ToList();
                    if (boczni.Count < 2)
                    {
                        throw new BrakPotrzebnychTerminowException($"Na mecz {Mecz.FormatTerminu(termin)} nie ma 2 wolnych sędziów bocznych.");
                    }
                    foreach (var s in boczni)
                    {
                        zajeci.Add((s, termin));
                    }

                    plan.Add((gospodarz, przyjezdny, termin, sedzia, boczni));
                }
            }

            foreach (var m in plan)
            {
                Terminarz.Add(new Mecz(m.Gospodarz, m.Przyjezdny, m.Termin, m.Sedzia, m.Boczni));
            }
            Aktualizuj();
        }

        static List<List<(Druzyna, Druzyna)>> UlozKolejki(List<Druzyna> druzyny)
        {
            int n = druzyny.Count;
            var uklad = new List<Druzyna>(druzyny);
            var pierwszaRunda = new List<List<(Druzyna, Druzyna)>>();

            for (int runda = 0; runda < n - 1; runda++)
            {
                var kolejka = new List<(Druzyna, Druzyna)>();
                for (int i = 0; i < n / 2; i++)
                {
                    var a = uklad[i];
                    var b = uklad[n - 1 - i];
                    bool aGospodarzem = i == 0 ? runda % 2 == 0 : i % 2 == 1;
                    kolejka.Add(aGospodarzem ? (a, b) : (b, a));
                }
                pierwszaRunda.Add(kolejka);

                var ostatni = uklad[n - 1];
                uklad.RemoveAt(n - 1);
                uklad.Insert(1, ostatni);
            }

            var wszystkie = new List<List<(Druzyna, Druzyna)>>(pierwszaRunda);
            foreach (var kolejka in pierwszaRunda)
            {
                wszystkie.Add(kolejka.Select(m => (m.Item2, m.Item1)).ToList());
            }
            return wszystkie;
        }

        public void PrzelozMecz(Mecz mecz, DateTime nowyTermin)
        {
            if (!Terminarz.Contains(mecz))
            {
                throw new ArgumentException("Tego meczu nie ma w terminarzu.");
            }
            if (nowyTermin == mecz.Termin)
            {
                return;
            }

            foreach (var inny in Terminarz.Where(m => m != mecz))
            {
                if (inny.Termin.Date == nowyTermin.Date)
                {
                    foreach (var druzyna in new[] { mecz.Gospodarz, mecz.Przyjezdny })
                    {
                        if (inny.CzyGra(druzyna))
                        {
                            throw new KolizjaTerminuException($"Drużyna {druzyna.Nazwa} ma już mecz {inny.Termin:dd.MM.yyyy}.");
                        }
                    }
                    if (inny.Stadion.Nazwa == mecz.Stadion.Nazwa)
                    {
                        throw new KolizjaTerminuException($"Na stadionie {mecz.Stadion.Nazwa} jest już mecz {inny.Termin:dd.MM.yyyy}.");
                    }
                    foreach (var sedzia in mecz.SedziowieBoczni)
                    {
                        if (inny.SedziowieBoczni.Contains(sedzia))
                        {
                            throw new KolizjaTerminuException($"Sędzia boczny {sedzia} ma już mecz {inny.Termin:dd.MM.yyyy}.");
                        }
                    }
                }
                if (TenSamTydzien(inny.Termin, nowyTermin) && inny.SedziaGlowny.Equals(mecz.SedziaGlowny))
                {
                    throw new KolizjaTerminuException($"Sędzia {mecz.SedziaGlowny.Imie} {mecz.SedziaGlowny.Nazwisko} prowadzi już mecz w tym tygodniu ({Mecz.FormatTerminu(inny.Termin)}).");
                }
            }

            mecz.ZwolnijTermin(mecz.Termin);
            mecz.Termin = nowyTermin;
            mecz.ZajmijTermin(nowyTermin);
            Aktualizuj();
        }

        public void UsunZespol(Druzyna druzyna)
        {
            zespoly.Remove(druzyna);
        }

        public void DodajZespol(Druzyna druzyna)
        {
            if (zespoly.Any(z => z.Nazwa == druzyna.Nazwa))
            {
                throw new ArgumentException($"Drużyna {druzyna.Nazwa} już gra w tej lidze.");
            }
            zespoly.Add(druzyna);
        }

        public void DodajWynik(Wynik wynik)
        {
            if (!Terminarz.Contains(wynik.Mecz))
            {
                throw new NieprawidlowoWprowadzonyWynikException("Tego meczu nie ma w terminarzu – możliwe, że ma już wpisany wynik.");
            }
            wynik.Waliduj();

            Terminarz.Remove(wynik.Mecz);
            Wyniki.Add(wynik);

            var gospodarz = wynik.Mecz.Gospodarz;
            var przyjezdny = wynik.Mecz.Przyjezdny;
            int bramkiGospodarza = wynik.WynikMeczu[0];
            int bramkiPrzyjezdnego = wynik.WynikMeczu[1];

            gospodarz.GoleStrzelone += bramkiGospodarza;
            gospodarz.GoleStracone += bramkiPrzyjezdnego;
            przyjezdny.GoleStrzelone += bramkiPrzyjezdnego;
            przyjezdny.GoleStracone += bramkiGospodarza;
            gospodarz.LiczbaRozegranychMeczow++;
            przyjezdny.LiczbaRozegranychMeczow++;

            if (bramkiGospodarza > bramkiPrzyjezdnego)
            {
                gospodarz.Punkty += 3;
            }
            else if (bramkiGospodarza == bramkiPrzyjezdnego)
            {
                gospodarz.Punkty += 1;
                przyjezdny.Punkty += 1;
            }
            else
            {
                przyjezdny.Punkty += 3;
            }

            foreach (var gol in wynik.Gole)
            {
                gol.Strzelec.LiczbaGoli++;
                if (gol.Asystujacy is not null)
                {
                    gol.Asystujacy.LiczbaAsyst++;
                }
            }

            foreach (var kartka in wynik.Kartki)
            {
                if (kartka.Kolor == TypKartki.zolta)
                {
                    kartka.Zawodnik.LiczbaZoltychKartek++;
                    wynik.Mecz.SedziaGlowny.DaneZolteKartki++;
                }
                else
                {
                    kartka.Zawodnik.LiczbaCzerwonychKartek++;
                    wynik.Mecz.SedziaGlowny.DaneCzerwoneKartki++;
                }
            }

            if (bramkiPrzyjezdnego == 0)
            {
                wynik.Wyjsciowa11Gospodarza.First(p => p.Rola == Pozycja.Bramkarz).LiczbaCzystychKont++;
            }
            if (bramkiGospodarza == 0)
            {
                wynik.Wyjsciowa11Przyjezdnego.First(p => p.Rola == Pozycja.Bramkarz).LiczbaCzystychKont++;
            }

            Aktualizuj();
        }

        public void Aktualizuj()
        {
            zespoly.Sort((x, y) => string.Compare(x.Nazwa, y.Nazwa, StringComparison.CurrentCulture));
            Terminarz.Sort((x, y) => DateTime.Compare(x.Termin, y.Termin));
        }

        public List<WierszKlasyfikacji> Klasyfikacja(RodzajKlasyfikacji rodzaj)
        {
            Func<Pilkarz, int> liczba = rodzaj switch
            {
                RodzajKlasyfikacji.Bramki => p => p.LiczbaGoli,
                RodzajKlasyfikacji.Asysty => p => p.LiczbaAsyst,
                RodzajKlasyfikacji.ZolteKartki => p => p.LiczbaZoltychKartek,
                RodzajKlasyfikacji.CzerwoneKartki => p => p.LiczbaCzerwonychKartek,
                _ => p => p.LiczbaCzystychKont
            };

            var posortowani = zespoly
                .SelectMany(d => d.Zawodnicy)
                .Where(p => liczba(p) > 0)
                .OrderByDescending(liczba)
                .ThenBy(p => p.Nazwisko, StringComparer.CurrentCulture)
                .ToList();

            var wiersze = new List<WierszKlasyfikacji>();
            for (int i = 0; i < posortowani.Count; i++)
            {
                int pozycja = i > 0 && liczba(posortowani[i]) == liczba(posortowani[i - 1]) ? wiersze[i - 1].Pozycja : i + 1;
                wiersze.Add(new WierszKlasyfikacji(pozycja, posortowani[i], liczba(posortowani[i])));
            }
            return wiersze;
        }

        public void DodajSedziegoGlownego(SedziaGlowny sedziaGlowny)
        {
            sedziowieGlowni.Add(sedziaGlowny);
        }

        public void UsunSedziegoGlownego(SedziaGlowny sedziaGlowny)
        {
            if (!sedziowieGlowni.Remove(sedziaGlowny))
            {
                throw new BrakTakiejOsobyNaLiscieException("Nie ma takiego sędziego głównego na liście.");
            }
        }

        public void DodajSedziegoBocznego(SedziaBoczny sedziaBoczny)
        {
            sedziowieBoczni.Add(sedziaBoczny);
        }

        public void UsunSedziegoBocznego(SedziaBoczny sedziaBoczny)
        {
            if (!sedziowieBoczni.Remove(sedziaBoczny))
            {
                throw new BrakTakiejOsobyNaLiscieException("Nie ma takiego sędziego bocznego na liście.");
            }
        }

        public void NowySezon(List<Druzyna> druzynyZAwansem, List<DateTime> noweTerminyMeczow, List<SedziaGlowny> sedziowieGlowni, List<SedziaBoczny> sedziowieBoczni)
        {
            if (druzynyZAwansem.Count != LiczbaZespolowSpadajacych)
            {
                throw new BlednaLiczbaZespolowException("Zespołów awansujących musi być tyle ile spadających.");
            }

            var spadajace = Tabela.TakeLast(LiczbaZespolowSpadajacych).ToList();
            var noweZespoly = zespoly.Except(spadajace).Concat(druzynyZAwansem).ToList();

            var nowaLiga = new Liga(noweZespoly, sedziowieGlowni, sedziowieBoczni, noweTerminyMeczow);

            foreach (var zespol in noweZespoly)
            {
                zespol.ZerujStatystyki();
                zespol.Terminarz = new List<DateTime>(nowaLiga.terminyMeczy);
                zespol.Stadion.Terminy = new List<DateTime>(nowaLiga.terminyMeczy);
            }

            zespoly = nowaLiga.zespoly;
            terminyMeczy = nowaLiga.terminyMeczy;
            this.sedziowieGlowni = nowaLiga.sedziowieGlowni;
            this.sedziowieBoczni = nowaLiga.sedziowieBoczni;
            LiczbaZespolowSpadajacych = nowaLiga.LiczbaZespolowSpadajacych;
            Terminarz.Clear();
            Wyniki.Clear();
            Aktualizuj();
        }

        public void ZapisXml(string nazwaPliku)
        {
            using StreamWriter sw = new StreamWriter(nazwaPliku);
            XmlSerializer xs = new XmlSerializer(typeof(Liga));
            xs.Serialize(sw, this);
        }

        public static Liga OdczytXml(string nazwaPliku)
        {
            using StreamReader sr = new StreamReader(nazwaPliku);
            XmlSerializer xs = new XmlSerializer(typeof(Liga));
            var liga = xs.Deserialize(sr) as Liga ?? throw new InvalidDataException("Plik nie zawiera danych ligi.");
            liga.PowiazReferencje();
            liga.Aktualizuj();
            return liga;
        }

        void PowiazReferencje()
        {
            var druzyny = new Dictionary<string, Druzyna>();
            var pilkarze = new Dictionary<string, Pilkarz>();
            foreach (var druzyna in zespoly)
            {
                druzyny.TryAdd(druzyna.Nazwa, druzyna);
                foreach (var pilkarz in druzyna.Zawodnicy)
                {
                    pilkarze.TryAdd(pilkarz.Klucz(), pilkarz);
                }
            }
            var glowni = new Dictionary<string, SedziaGlowny>();
            foreach (var sedzia in sedziowieGlowni)
            {
                glowni.TryAdd(sedzia.Klucz(), sedzia);
            }
            var boczni = new Dictionary<string, SedziaBoczny>();
            foreach (var sedzia in sedziowieBoczni)
            {
                boczni.TryAdd(sedzia.Klucz(), sedzia);
            }

            Druzyna D(Druzyna d) => druzyny.TryGetValue(d.Nazwa, out var x) ? x : d;
            Pilkarz P(Pilkarz p) => pilkarze.TryGetValue(p.Klucz(), out var x) ? x : p;
            SedziaGlowny SG(SedziaGlowny s) => glowni.TryGetValue(s.Klucz(), out var x) ? x : s;
            SedziaBoczny SB(SedziaBoczny s) => boczni.TryGetValue(s.Klucz(), out var x) ? x : s;

            void PowiazMecz(Mecz mecz)
            {
                mecz.Gospodarz = D(mecz.Gospodarz);
                mecz.Przyjezdny = D(mecz.Przyjezdny);
                if (mecz.Stadion.Nazwa == mecz.Gospodarz.Stadion.Nazwa)
                {
                    mecz.Stadion = mecz.Gospodarz.Stadion;
                }
                mecz.SedziaGlowny = SG(mecz.SedziaGlowny);
                if (mecz.SedziowieBoczni.Count == 2)
                {
                    mecz.SedziowieBoczni = mecz.SedziowieBoczni.Select(SB).ToList();
                }
            }

            foreach (var mecz in Terminarz)
            {
                PowiazMecz(mecz);
            }

            foreach (var wynik in Wyniki)
            {
                PowiazMecz(wynik.Mecz);
                wynik.Wyjsciowa11Gospodarza = wynik.Wyjsciowa11Gospodarza.Select(P).ToList();
                wynik.Wyjsciowa11Przyjezdnego = wynik.Wyjsciowa11Przyjezdnego.Select(P).ToList();
                foreach (var gol in wynik.Gole)
                {
                    gol.Strzelec = P(gol.Strzelec);
                    if (gol.Asystujacy is not null)
                    {
                        gol.Asystujacy = P(gol.Asystujacy);
                    }
                }
                foreach (var kartka in wynik.Kartki)
                {
                    kartka.Zawodnik = P(kartka.Zawodnik);
                }
                foreach (var zmiana in wynik.Zmiany)
                {
                    zmiana.Schodzacy = P(zmiana.Schodzacy);
                    zmiana.Wchodzacy = P(zmiana.Wchodzacy);
                }
            }

            var identyfikatory = Terminarz.Select(m => m.Id).Concat(Wyniki.Select(w => w.Mecz.Id)).ToList();
            if (identyfikatory.Count > 0)
            {
                Mecz.Licznik = Math.Max(Mecz.Licznik, identyfikatory.Max() + 1);
            }
        }
    }
}

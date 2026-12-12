using System.Text;

namespace LigaPilkarska
{
    public class Wynik
    {
        public const int MinimalnaMinuta = 1;
        public const int MaksymalnaMinuta = 120;

        public Mecz Mecz { get; set; } = new Mecz();
        public List<int> WynikMeczu { get; set; } = new List<int>();
        public List<Gol> Gole { get; set; } = new List<Gol>();
        public List<Kartka> Kartki { get; set; } = new List<Kartka>();
        public List<Zmiana> Zmiany { get; set; } = new List<Zmiana>();
        public int SprzedaneBilety { get; set; }
        public List<Pilkarz> Wyjsciowa11Gospodarza { get; set; } = new List<Pilkarz>();
        public List<Pilkarz> Wyjsciowa11Przyjezdnego { get; set; } = new List<Pilkarz>();

        public Wynik()
        {
        }

        public Wynik(Mecz mecz, List<int> wynikMeczu, List<Gol> gole, List<Kartka> kartki, List<Zmiana> zmiany, int sprzedaneBilety, List<Pilkarz> sklad1, List<Pilkarz> sklad2)
        {
            Mecz = mecz;
            WynikMeczu = new List<int>(wynikMeczu);
            Gole = new List<Gol>(gole);
            Kartki = new List<Kartka>(kartki);
            Zmiany = new List<Zmiana>(zmiany);
            SprzedaneBilety = sprzedaneBilety;
            Wyjsciowa11Gospodarza = new List<Pilkarz>(sklad1);
            Wyjsciowa11Przyjezdnego = new List<Pilkarz>(sklad2);

            Waliduj();
        }

        public void Waliduj()
        {
            if (WynikMeczu.Count != 2 || WynikMeczu[0] < 0 || WynikMeczu[1] < 0)
            {
                throw new NieprawidlowoWprowadzonyWynikException("Zły format wprowadzonego wyniku.");
            }
            if (SprzedaneBilety < 0 || SprzedaneBilety > Mecz.Stadion.Pojemnosc)
            {
                throw new BlednaLiczbaSprzedanychBiletowException($"Liczba sprzedanych biletów musi być z przedziału 0–{Mecz.Stadion.Pojemnosc}.");
            }

            SprawdzSklad(Wyjsciowa11Gospodarza, Mecz.Gospodarz);
            SprawdzSklad(Wyjsciowa11Przyjezdnego, Mecz.Przyjezdny);
            SprawdzZmiany();
            SprawdzKartki();
            SprawdzGole();
        }

        public Druzyna? DruzynaZawodnika(Pilkarz pilkarz)
        {
            if (Mecz.Gospodarz.Zawodnicy.Contains(pilkarz))
            {
                return Mecz.Gospodarz;
            }
            if (Mecz.Przyjezdny.Zawodnicy.Contains(pilkarz))
            {
                return Mecz.Przyjezdny;
            }
            return null;
        }

        public bool CzyNaBoisku(Pilkarz pilkarz, int minuta)
        {
            int wejscie = MinutaWejscia(pilkarz);
            return wejscie >= 0 && wejscie <= minuta && minuta <= MinutaZejscia(pilkarz);
        }

        int MinutaWejscia(Pilkarz pilkarz)
        {
            if (Wyjsciowa11Gospodarza.Contains(pilkarz) || Wyjsciowa11Przyjezdnego.Contains(pilkarz))
            {
                return 0;
            }
            var wejscia = Zmiany.Where(z => z.Wchodzacy.Equals(pilkarz)).Select(z => z.Minuta).ToList();
            return wejscia.Count > 0 ? wejscia.Min() : -1;
        }

        int MinutaZejscia(Pilkarz pilkarz)
        {
            var zejscia = new List<int>();
            zejscia.AddRange(Zmiany.Where(z => z.Schodzacy.Equals(pilkarz)).Select(z => z.Minuta));
            zejscia.AddRange(Kartki.Where(k => k.Zawodnik.Equals(pilkarz) && k.Kolor == TypKartki.czerwona).Select(k => k.Minuta));

            var zolte = Kartki.Where(k => k.Zawodnik.Equals(pilkarz) && k.Kolor == TypKartki.zolta).Select(k => k.Minuta).OrderBy(m => m).ToList();
            if (zolte.Count >= 2)
            {
                zejscia.Add(zolte[1]);
            }

            return zejscia.Count > 0 ? zejscia.Min() : int.MaxValue;
        }

        static void SprawdzMinute(int minuta)
        {
            if (minuta < MinimalnaMinuta || minuta > MaksymalnaMinuta)
            {
                throw new NieprawidlowoWprowadzonyWynikException($"Minuta musi być liczbą z przedziału {MinimalnaMinuta}–{MaksymalnaMinuta}.");
            }
        }

        static void SprawdzSklad(List<Pilkarz> sklad, Druzyna druzyna)
        {
            if (sklad.Count != 11)
            {
                throw new BlednieWprowadzonySkladException($"Wyjściowy skład drużyny {druzyna.Nazwa} musi składać się z 11 zawodników.");
            }
            if (sklad.Distinct().Count() != sklad.Count)
            {
                throw new BlednieWprowadzonySkladException($"W wyjściowym składzie drużyny {druzyna.Nazwa} ktoś został wpisany dwa razy.");
            }
            foreach (var pilkarz in sklad)
            {
                if (!druzyna.Zawodnicy.Contains(pilkarz))
                {
                    throw new BlednieWprowadzonySkladException($"{pilkarz.Imie} {pilkarz.Nazwisko} nie należy do drużyny {druzyna.Nazwa}.");
                }
            }
            if (sklad.Count(p => p.Rola == Pozycja.Bramkarz) != 1)
            {
                throw new BlednieWprowadzonySkladException($"W wyjściowym składzie drużyny {druzyna.Nazwa} powinien być jeden bramkarz.");
            }
        }

        void SprawdzZmiany()
        {
            foreach (var zmiana in Zmiany.OrderBy(z => z.Minuta))
            {
                SprawdzMinute(zmiana.Minuta);

                if (zmiana.Schodzacy.Equals(zmiana.Wchodzacy))
                {
                    throw new NieprawidlowoWprowadzonyWynikException("Zawodnik nie może zmienić sam siebie.");
                }

                var druzyna = DruzynaZawodnika(zmiana.Schodzacy);
                if (druzyna is null || DruzynaZawodnika(zmiana.Wchodzacy) != druzyna)
                {
                    throw new NieprawidlowoWprowadzonyWynikException("Zmiana musi dotyczyć zawodników jednej z drużyn grających w meczu i tej samej drużyny.");
                }

                if (Wyjsciowa11Gospodarza.Contains(zmiana.Wchodzacy) || Wyjsciowa11Przyjezdnego.Contains(zmiana.Wchodzacy)
                    || Zmiany.Count(z => z.Wchodzacy.Equals(zmiana.Wchodzacy)) > 1)
                {
                    throw new NieprawidlowoWprowadzonyWynikException($"{zmiana.Wchodzacy.Imie} {zmiana.Wchodzacy.Nazwisko} był już na boisku i nie może wejść ponownie.");
                }

                int wejscie = MinutaWejscia(zmiana.Schodzacy);
                bool schodziWczesniej = Zmiany.Any(z => z != zmiana && z.Schodzacy.Equals(zmiana.Schodzacy) && z.Minuta <= zmiana.Minuta);
                bool wyrzuconyWczesniej = Kartki.Any(k => k.Zawodnik.Equals(zmiana.Schodzacy) && k.Kolor == TypKartki.czerwona && k.Minuta < zmiana.Minuta);
                if (wejscie < 0 || wejscie > zmiana.Minuta || schodziWczesniej || wyrzuconyWczesniej)
                {
                    throw new ZawodnikaNieByloNaBoiskuException($"Zawodnika schodzącego ({zmiana.Schodzacy.Imie} {zmiana.Schodzacy.Nazwisko}) nie było na boisku w {zmiana.Minuta}. minucie.");
                }
            }
        }

        void SprawdzKartki()
        {
            foreach (var kartka in Kartki)
            {
                SprawdzMinute(kartka.Minuta);

                if (DruzynaZawodnika(kartka.Zawodnik) is null)
                {
                    throw new NieprawidlowoWprowadzonyWynikException($"{kartka.Zawodnik.Imie} {kartka.Zawodnik.Nazwisko} nie gra w żadnej z drużyn tego meczu.");
                }
                if (!CzyNaBoisku(kartka.Zawodnik, kartka.Minuta))
                {
                    throw new ZawodnikaNieByloNaBoiskuException($"Zawodnika, który otrzymał kartkę ({kartka.Zawodnik.Imie} {kartka.Zawodnik.Nazwisko}), nie było na boisku w {kartka.Minuta}. minucie.");
                }
            }

            foreach (var grupa in Kartki.GroupBy(k => k.Zawodnik))
            {
                if (grupa.Count(k => k.Kolor == TypKartki.zolta) > 2 || grupa.Count(k => k.Kolor == TypKartki.czerwona) > 1)
                {
                    throw new NieprawidlowoWprowadzonyWynikException($"{grupa.Key.Imie} {grupa.Key.Nazwisko} ma za dużo kartek.");
                }
            }
        }

        void SprawdzGole()
        {
            foreach (var gol in Gole)
            {
                SprawdzMinute(gol.Minuta);

                var druzyna = DruzynaZawodnika(gol.Strzelec);
                if (druzyna is null)
                {
                    throw new NieprawidlowoWprowadzonyWynikException($"{gol.Strzelec.Imie} {gol.Strzelec.Nazwisko} nie gra w żadnej z drużyn tego meczu.");
                }
                if (!CzyNaBoisku(gol.Strzelec, gol.Minuta))
                {
                    throw new ZawodnikaNieByloNaBoiskuException($"Strzelca ({gol.Strzelec.Imie} {gol.Strzelec.Nazwisko}) nie było na boisku w {gol.Minuta}. minucie.");
                }

                if (gol.Asystujacy is null)
                {
                    continue;
                }
                if (gol.Typ == TypBramki.Karny)
                {
                    throw new NieprawidlowoWprowadzonyWynikException("Gol z rzutu karnego nie może mieć asysty.");
                }
                if (gol.Asystujacy.Equals(gol.Strzelec))
                {
                    throw new NieprawidlowoWprowadzonyWynikException("Strzelec nie może asystować sam sobie.");
                }
                if (DruzynaZawodnika(gol.Asystujacy) != druzyna)
                {
                    throw new NieprawidlowoWprowadzonyWynikException("Asystujący musi być z tej samej drużyny co strzelec.");
                }
                if (!CzyNaBoisku(gol.Asystujacy, gol.Minuta))
                {
                    throw new ZawodnikaNieByloNaBoiskuException($"Asystującego ({gol.Asystujacy.Imie} {gol.Asystujacy.Nazwisko}) nie było na boisku w {gol.Minuta}. minucie.");
                }
            }

            SprawdzLiczbeGoli(Mecz.Gospodarz, WynikMeczu[0]);
            SprawdzLiczbeGoli(Mecz.Przyjezdny, WynikMeczu[1]);
        }

        void SprawdzLiczbeGoli(Druzyna druzyna, int oczekiwane)
        {
            int strzelone = Gole.Count(g => DruzynaZawodnika(g.Strzelec) == druzyna);
            if (strzelone != oczekiwane)
            {
                throw new NieprawidlowoWprowadzonyWynikException($"Liczba wprowadzonych goli drużyny {druzyna.Nazwa} ({strzelone}) nie zgadza się z wynikiem ({oczekiwane}).");
            }
        }

        public string DokladniejszyWynik()
        {
            StringBuilder sb = new StringBuilder();
            sb.AppendLine(ToString());
            sb.AppendLine($"{Mecz.FormatTerminu(Mecz.Termin)}, {Mecz.Stadion.Nazwa}, widzów: {SprzedaneBilety}");

            DopiszSekcje(sb, "Gole:", Gole.OrderBy(g => g.Minuta));
            DopiszSekcje(sb, "Kartki:", Kartki.OrderBy(k => k.Minuta));
            DopiszSekcje(sb, "Zmiany:", Zmiany.OrderBy(z => z.Minuta));

            return sb.ToString();
        }

        static void DopiszSekcje<T>(StringBuilder sb, string naglowek, IEnumerable<T> elementy)
        {
            var lista = elementy.ToList();
            if (lista.Count == 0)
            {
                return;
            }
            sb.AppendLine(naglowek);
            foreach (var element in lista)
            {
                sb.AppendLine(element?.ToString());
            }
        }

        public override string ToString()
        {
            if (WynikMeczu.Count != 2)
            {
                return $"{Mecz.Gospodarz} - {Mecz.Przyjezdny}";
            }
            return $"{Mecz.Gospodarz} {WynikMeczu[0]}:{WynikMeczu[1]} {Mecz.Przyjezdny}";
        }
    }
}

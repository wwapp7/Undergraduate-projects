using System.Collections.ObjectModel;
using System.Globalization;
using System.Windows;
using System.Windows.Controls;

namespace LigaPilkarska.Wpf
{
    public partial class DodajWynik : Window
    {
        const int MaksymalnaLiczbaGoli = 15;

        readonly Liga liga;
        readonly ObservableCollection<Zdarzenie> zdarzenia = new ObservableCollection<Zdarzenie>();
        List<ZawodnikDoWyboru> zawodnicyGospodarza = new List<ZawodnikDoWyboru>();
        List<ZawodnikDoWyboru> zawodnicyPrzyjezdnego = new List<ZawodnikDoWyboru>();

        public DodajWynik(Liga liga)
        {
            InitializeComponent();
            this.liga = liga;

            GoleGospodarza.ItemsSource = Enumerable.Range(0, MaksymalnaLiczbaGoli + 1).ToList();
            GolePrzyjezdnego.ItemsSource = Enumerable.Range(0, MaksymalnaLiczbaGoli + 1).ToList();
            GoleGospodarza.SelectedIndex = 0;
            GolePrzyjezdnego.SelectedIndex = 0;
            WyswietlZdarzenia.ItemsSource = zdarzenia;

            WyborMeczu.ItemsSource = liga.Terminarz.ToList();
            WyborMeczu.SelectedIndex = 0;
        }

        Mecz? AktualnyMecz => WyborMeczu.SelectedItem as Mecz;

        void WybranyMecz(object sender, SelectionChangedEventArgs e)
        {
            zdarzenia.Clear();

            var mecz = AktualnyMecz;
            if (mecz is null)
            {
                return;
            }

            zawodnicyGospodarza = ZawodnicyDoWyboru(mecz.Gospodarz);
            zawodnicyPrzyjezdnego = ZawodnicyDoWyboru(mecz.Przyjezdny);
            DruzynaGospodarza.ItemsSource = zawodnicyGospodarza;
            DruzynaPrzyjezdnego.ItemsSource = zawodnicyPrzyjezdnego;
            NazwaGospodarza.Text = $"{mecz.Gospodarz.Nazwa} (gospodarz)";
            NazwaPrzyjezdnego.Text = $"{mecz.Przyjezdny.Nazwa} (gość)";
            SkrotGospodarza.Text = mecz.Gospodarz.Nazwa;
            SkrotPrzyjezdnego.Text = mecz.Przyjezdny.Nazwa;
            PojemnoscStadionu.Text = $"pojemność stadionu: {mecz.Stadion.Pojemnosc:N0}";
            LiczbaBiletow.Text = "";
        }

        static List<ZawodnikDoWyboru> ZawodnicyDoWyboru(Druzyna druzyna)
        {
            var posortowani = druzyna.Zawodnicy.OrderBy(p => p.NumerKoszulki).ToList();
            var bramkarz = posortowani.FirstOrDefault(p => p.Rola == Pozycja.Bramkarz);
            var domyslni = posortowani.Where(p => p.Rola != Pozycja.Bramkarz).Take(10).ToList();
            if (bramkarz is not null)
            {
                domyslni.Add(bramkarz);
            }

            return posortowani
                .Select(p => new ZawodnikDoWyboru(p) { CzyWybrany = domyslni.Contains(p) })
                .ToList();
        }

        List<Pilkarz>? ZawodnicyMeczu()
        {
            var mecz = AktualnyMecz;
            if (mecz is null)
            {
                Komunikaty.Blad(this, "Najpierw wybierz mecz.");
                return null;
            }
            return mecz.Gospodarz.Zawodnicy.Concat(mecz.Przyjezdny.Zawodnicy).ToList();
        }

        void Btn_DodajGola(object sender, RoutedEventArgs e)
        {
            var zawodnicy = ZawodnicyMeczu();
            if (zawodnicy is null)
            {
                return;
            }

            var okno = new DodajGola(zawodnicy) { Owner = this };
            if (okno.ShowDialog() == true && okno.CreatedGoal is not null)
            {
                zdarzenia.Add(new Zdarzenie("Gol", okno.CreatedGoal));
            }
        }

        void Btn_DodajKartke(object sender, RoutedEventArgs e)
        {
            var zawodnicy = ZawodnicyMeczu();
            if (zawodnicy is null)
            {
                return;
            }

            var okno = new DodajKartke(zawodnicy) { Owner = this };
            if (okno.ShowDialog() == true && okno.CreatedKartka is not null)
            {
                zdarzenia.Add(new Zdarzenie("Kartka", okno.CreatedKartka));
            }
        }

        void Btn_DodajZmiane(object sender, RoutedEventArgs e)
        {
            var zawodnicy = ZawodnicyMeczu();
            if (zawodnicy is null)
            {
                return;
            }

            var okno = new DodajZmiane(zawodnicy) { Owner = this };
            if (okno.ShowDialog() == true && okno.CreatedZmiana is not null)
            {
                zdarzenia.Add(new Zdarzenie("Zmiana", okno.CreatedZmiana));
            }
        }

        void Btn_UsunZdarzenie(object sender, RoutedEventArgs e)
        {
            if (WyswietlZdarzenia.SelectedItem is Zdarzenie zdarzenie)
            {
                zdarzenia.Remove(zdarzenie);
            }
            else
            {
                Komunikaty.Blad(this, "Zaznacz na liście zdarzenie do usunięcia.");
            }
        }

        void Btn_DodajW(object sender, RoutedEventArgs e)
        {
            var mecz = AktualnyMecz;
            if (mecz is null)
            {
                Komunikaty.Blad(this, "Najpierw wybierz mecz.");
                return;
            }
            if (GoleGospodarza.SelectedItem is not int bramkiGospodarza || GolePrzyjezdnego.SelectedItem is not int bramkiPrzyjezdnego)
            {
                Komunikaty.Blad(this, "Wybierz wynik meczu.");
                return;
            }
            if (!int.TryParse(LiczbaBiletow.Text.Trim(), NumberStyles.Integer, CultureInfo.InvariantCulture, out int bilety))
            {
                Komunikaty.Blad(this, "Wpisz liczbę sprzedanych biletów (liczba całkowita).");
                return;
            }

            var sklad1 = zawodnicyGospodarza.Where(z => z.CzyWybrany).Select(z => z.Pilkarz).ToList();
            var sklad2 = zawodnicyPrzyjezdnego.Where(z => z.CzyWybrany).Select(z => z.Pilkarz).ToList();

            try
            {
                var wynik = new Wynik(mecz, new List<int> { bramkiGospodarza, bramkiPrzyjezdnego },
                    zdarzenia.Select(z => z.Obiekt).OfType<Gol>().ToList(),
                    zdarzenia.Select(z => z.Obiekt).OfType<Kartka>().ToList(),
                    zdarzenia.Select(z => z.Obiekt).OfType<Zmiana>().ToList(),
                    bilety, sklad1, sklad2);
                liga.DodajWynik(wynik);
            }
            catch (Exception ex)
            {
                Komunikaty.Blad(this, ex.Message);
                return;
            }

            DialogResult = true;
        }
    }

    public class ZawodnikDoWyboru
    {
        public ZawodnikDoWyboru(Pilkarz pilkarz)
        {
            Pilkarz = pilkarz;
        }

        public Pilkarz Pilkarz { get; }
        public bool CzyWybrany { get; set; }
        public string Opis => $"{Pilkarz.NumerKoszulki}. {Pilkarz.Imie} {Pilkarz.Nazwisko} ({Pilkarz.Rola})";
    }

    public class Zdarzenie
    {
        public Zdarzenie(string rodzaj, object obiekt)
        {
            Rodzaj = rodzaj;
            Obiekt = obiekt;
        }

        public string Rodzaj { get; }
        public object Obiekt { get; }

        public override string ToString()
        {
            return $"{Rodzaj}: {Obiekt}";
        }
    }
}

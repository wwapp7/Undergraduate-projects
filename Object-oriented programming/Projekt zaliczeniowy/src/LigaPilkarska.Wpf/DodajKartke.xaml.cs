using System.Windows;

namespace LigaPilkarska.Wpf
{
    public partial class DodajKartke : Window
    {
        public Kartka? CreatedKartka { get; private set; }

        public DodajKartke(List<Pilkarz> pilkarze)
        {
            InitializeComponent();

            KolorKartki.ItemsSource = Enum.GetValues<TypKartki>();
            KolorKartki.SelectedItem = TypKartki.zolta;
            Zawodnik.ItemsSource = pilkarze;
        }

        void Btn_DodajK(object sender, RoutedEventArgs e)
        {
            if (KolorKartki.SelectedItem is not TypKartki kolor)
            {
                Komunikaty.Blad(this, "Wybierz kolor kartki.");
                return;
            }
            if (Zawodnik.SelectedItem is not Pilkarz zawodnik)
            {
                Komunikaty.Blad(this, "Wybierz zawodnika.");
                return;
            }
            if (!Komunikaty.SprobujOdczytacMinute(MinutaKartki.Text, out int minuta))
            {
                Komunikaty.Blad(this, Komunikaty.BlednaMinuta);
                return;
            }

            CreatedKartka = new Kartka(zawodnik, minuta, kolor);
            DialogResult = true;
        }
    }
}

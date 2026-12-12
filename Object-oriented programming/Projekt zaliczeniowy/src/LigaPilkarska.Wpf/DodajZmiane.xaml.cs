using System.Windows;

namespace LigaPilkarska.Wpf
{
    public partial class DodajZmiane : Window
    {
        public Zmiana? CreatedZmiana { get; private set; }

        public DodajZmiane(List<Pilkarz> zawodnicy)
        {
            InitializeComponent();

            ZawodnikSchodzacy.ItemsSource = zawodnicy;
            ZawodnikWchodzacy.ItemsSource = zawodnicy;
        }

        void Btn_DodajZ(object sender, RoutedEventArgs e)
        {
            if (ZawodnikSchodzacy.SelectedItem is not Pilkarz schodzacy || ZawodnikWchodzacy.SelectedItem is not Pilkarz wchodzacy)
            {
                Komunikaty.Blad(this, "Wybierz zawodnika schodzącego i wchodzącego.");
                return;
            }
            if (schodzacy.Equals(wchodzacy))
            {
                Komunikaty.Blad(this, "Zawodnik nie może zmienić sam siebie.");
                return;
            }
            if (!Komunikaty.SprobujOdczytacMinute(MinutaZmiany.Text, out int minuta))
            {
                Komunikaty.Blad(this, Komunikaty.BlednaMinuta);
                return;
            }

            CreatedZmiana = new Zmiana(schodzacy, wchodzacy, minuta);
            DialogResult = true;
        }
    }
}

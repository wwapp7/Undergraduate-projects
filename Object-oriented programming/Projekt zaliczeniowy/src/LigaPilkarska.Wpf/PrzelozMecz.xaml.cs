using System.Globalization;
using System.Windows;
using System.Windows.Controls;

namespace LigaPilkarska.Wpf
{
    public partial class PrzelozMecz : Window
    {
        readonly Liga liga;

        public PrzelozMecz(Liga liga)
        {
            InitializeComponent();
            this.liga = liga;

            WyborMeczu.ItemsSource = liga.Terminarz.ToList();
            WyborMeczu.SelectedIndex = 0;
        }

        void WybranyMecz(object sender, SelectionChangedEventArgs e)
        {
            if (WyborMeczu.SelectedItem is Mecz mecz)
            {
                NowaData.SelectedDate = mecz.Termin.Date;
                NowaGodzina.Text = mecz.Termin.ToString("HH:mm", CultureInfo.InvariantCulture);
            }
        }

        void Btn_Zatwierdz(object sender, RoutedEventArgs e)
        {
            if (WyborMeczu.SelectedItem is not Mecz mecz)
            {
                Komunikaty.Blad(this, "Wybierz mecz.");
                return;
            }
            if (NowaData.SelectedDate is not DateTime data)
            {
                Komunikaty.Blad(this, "Wybierz nową datę meczu.");
                return;
            }
            if (!TimeSpan.TryParseExact(NowaGodzina.Text.Trim(), new[] { @"h\:mm", @"hh\:mm" }, CultureInfo.InvariantCulture, out var godzina)
                || godzina >= TimeSpan.FromDays(1))
            {
                Komunikaty.Blad(this, "Wpisz godzinę w formacie GG:MM, np. 18:00.");
                return;
            }

            var nowyTermin = data.Date + godzina;
            if (nowyTermin == mecz.Termin)
            {
                Komunikaty.Blad(this, "Nowy termin jest taki sam jak obecny.");
                return;
            }

            try
            {
                liga.PrzelozMecz(mecz, nowyTermin);
            }
            catch (Exception ex)
            {
                Komunikaty.Blad(this, ex.Message);
                return;
            }

            Komunikaty.Informacja(this, $"Mecz {mecz.Gospodarz} - {mecz.Przyjezdny} przełożono na {Mecz.FormatTerminu(nowyTermin)}.");
            DialogResult = true;
        }
    }
}

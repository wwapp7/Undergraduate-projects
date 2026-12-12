using System.Globalization;
using System.Windows;

namespace LigaPilkarska.Wpf
{
    public static class Komunikaty
    {
        public static void Blad(Window wlasciciel, string tresc)
        {
            MessageBox.Show(wlasciciel, tresc, "Błąd", MessageBoxButton.OK, MessageBoxImage.Warning);
        }

        public static void Informacja(Window wlasciciel, string tresc)
        {
            MessageBox.Show(wlasciciel, tresc, "Liga piłkarska", MessageBoxButton.OK, MessageBoxImage.Information);
        }

        public static bool SprobujOdczytacMinute(string tekst, out int minuta)
        {
            return int.TryParse(tekst.Trim(), NumberStyles.Integer, CultureInfo.InvariantCulture, out minuta)
                && minuta >= Wynik.MinimalnaMinuta
                && minuta <= Wynik.MaksymalnaMinuta;
        }

        public static string BlednaMinuta => $"Wpisz minutę jako liczbę z przedziału {Wynik.MinimalnaMinuta}–{Wynik.MaksymalnaMinuta}.";
    }
}

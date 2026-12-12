using System.Windows;
using System.Windows.Controls;
using Microsoft.Win32;

namespace LigaPilkarska.Wpf
{
    public partial class MainWindow : Window
    {
        const string FiltrPlikow = "Pliki XML (*.xml)|*.xml|Wszystkie pliki (*.*)|*.*";

        Liga liga = new Liga();
        string? sciezkaPliku;
        RodzajKlasyfikacji rodzajKlasyfikacji = RodzajKlasyfikacji.Bramki;
        ListView aktualnyWidok;

        public MainWindow()
        {
            InitializeComponent();
            aktualnyWidok = lvTabela;
            Odswiez();
        }

        bool CzyLigaWczytana => liga.Zespoly.Count > 0;

        bool SprawdzCzyLigaWczytana()
        {
            if (CzyLigaWczytana)
            {
                return true;
            }
            Komunikaty.Blad(this, "Najpierw wczytaj plik z ligą, np. dane/przykladowa-liga.xml.");
            return false;
        }

        void Btn_Wczytaj(object sender, RoutedEventArgs e)
        {
            var okno = new OpenFileDialog { Filter = FiltrPlikow, Title = "Wczytaj ligę" };
            if (okno.ShowDialog(this) != true)
            {
                return;
            }

            try
            {
                liga = Liga.OdczytXml(okno.FileName);
                sciezkaPliku = okno.FileName;
            }
            catch (Exception ex)
            {
                string szczegoly = ex.InnerException is null ? ex.Message : $"{ex.Message}\n{ex.InnerException.Message}";
                Komunikaty.Blad(this, $"Nie udało się wczytać pliku.\n\n{szczegoly}");
                return;
            }

            Odswiez();
        }

        void Btn_Zapisz(object sender, RoutedEventArgs e)
        {
            if (!SprawdzCzyLigaWczytana())
            {
                return;
            }

            var okno = new SaveFileDialog
            {
                Filter = FiltrPlikow,
                Title = "Zapisz ligę",
                FileName = sciezkaPliku is null ? "liga.xml" : System.IO.Path.GetFileName(sciezkaPliku)
            };
            if (okno.ShowDialog(this) != true)
            {
                return;
            }

            try
            {
                liga.ZapisXml(okno.FileName);
                sciezkaPliku = okno.FileName;
            }
            catch (Exception ex)
            {
                Komunikaty.Blad(this, $"Nie udało się zapisać pliku.\n\n{ex.Message}");
                return;
            }

            Odswiez();
            Komunikaty.Informacja(this, "Liga została zapisana.");
        }

        void Btn_DodajWynik(object sender, RoutedEventArgs e)
        {
            if (!SprawdzCzyLigaWczytana())
            {
                return;
            }
            if (liga.Terminarz.Count == 0)
            {
                Komunikaty.Informacja(this, "Wszystkie mecze mają już wpisane wyniki.");
                return;
            }

            var okno = new DodajWynik(liga) { Owner = this };
            if (okno.ShowDialog() == true)
            {
                Odswiez();
            }
        }

        void Btn_PrzelozMecz(object sender, RoutedEventArgs e)
        {
            if (!SprawdzCzyLigaWczytana())
            {
                return;
            }
            if (liga.Terminarz.Count == 0)
            {
                Komunikaty.Informacja(this, "Nie ma już nierozegranych meczów.");
                return;
            }

            var okno = new PrzelozMecz(liga) { Owner = this };
            if (okno.ShowDialog() == true)
            {
                Odswiez();
            }
        }

        void Odswiez()
        {
            liga.Aktualizuj();

            lvTabela.ItemsSource = liga.Tabela.Select((d, i) => new WierszTabeli(i + 1, d)).ToList();
            lvKlasyfikacja.ItemsSource = liga.Klasyfikacja(rodzajKlasyfikacji);
            kolumnaLiczba.Header = NazwaKlasyfikacji(rodzajKlasyfikacji);
            lvTerminarz.ItemsSource = liga.Terminarz.ToList();
            lvWyniki.ItemsSource = liga.Wyniki.ToList();

            if (sciezkaPliku is null)
            {
                Title = "Liga piłkarska";
                txtPodtytul.Text = "Tabela, terminarz, wyniki i klasyfikacje w jednym miejscu";
                txtStatus.Text = "Nie wczytano jeszcze żadnej ligi.";
            }
            else
            {
                int wszystkie = liga.Wyniki.Count + liga.Terminarz.Count;
                Title = $"Liga piłkarska – {System.IO.Path.GetFileName(sciezkaPliku)}";
                txtPodtytul.Text = $"Drużyny: {liga.Zespoly.Count}  ·  rozegrane mecze: {liga.Wyniki.Count} z {wszystkie}";
                txtStatus.Text = $"Plik: {sciezkaPliku}";
            }

            PokazWidok(aktualnyWidok);
        }

        static string NazwaKlasyfikacji(RodzajKlasyfikacji rodzaj)
        {
            return rodzaj switch
            {
                RodzajKlasyfikacji.Bramki => "Bramki",
                RodzajKlasyfikacji.Asysty => "Asysty",
                RodzajKlasyfikacji.ZolteKartki => "Żółte kartki",
                RodzajKlasyfikacji.CzerwoneKartki => "Czerwone kartki",
                _ => "Czyste konta"
            };
        }

        void PokazWidok(ListView widok)
        {
            aktualnyWidok = widok;

            foreach (var lista in new[] { lvTabela, lvKlasyfikacja, lvTerminarz, lvWyniki })
            {
                lista.Visibility = lista == widok && CzyLigaWczytana ? Visibility.Visible : Visibility.Collapsed;
            }
            panelPusty.Visibility = CzyLigaWczytana ? Visibility.Collapsed : Visibility.Visible;

            txtNaglowekWidoku.Text = widok == lvKlasyfikacja ? $"Klasyfikacja: {NazwaKlasyfikacji(rodzajKlasyfikacji).ToLower()}"
                : widok == lvTerminarz ? "Terminarz"
                : widok == lvWyniki ? "Wyniki"
                : "Tabela";

            var przyciski = new (Button Przycisk, ListView Widok)[]
            {
                (btnTabela, lvTabela), (btnKlasyfikacje, lvKlasyfikacja), (btnTerminarz, lvTerminarz), (btnWyniki, lvWyniki)
            };
            foreach (var (przycisk, docelowy) in przyciski)
            {
                bool aktywny = docelowy == widok;
                przycisk.FontWeight = aktywny ? FontWeights.SemiBold : FontWeights.Normal;
                if (aktywny)
                {
                    przycisk.SetResourceReference(StyleProperty, "AccentButtonStyle");
                }
                else
                {
                    przycisk.ClearValue(StyleProperty);
                }
            }
        }

        void Btn_Tabela(object sender, RoutedEventArgs e)
        {
            PokazWidok(lvTabela);
        }

        void Btn_Terminarz(object sender, RoutedEventArgs e)
        {
            PokazWidok(lvTerminarz);
        }

        void Btn_Wyniki(object sender, RoutedEventArgs e)
        {
            PokazWidok(lvWyniki);
        }

        void Btn_Klasyfikacje(object sender, RoutedEventArgs e)
        {
            popupKlasyfikacje.IsOpen = !popupKlasyfikacje.IsOpen;
        }

        void Btn_WybierzKlasyfikacje(object sender, RoutedEventArgs e)
        {
            if (sender is Button przycisk && przycisk.Tag is string tag && Enum.TryParse(tag, out RodzajKlasyfikacji rodzaj))
            {
                rodzajKlasyfikacji = rodzaj;
                aktualnyWidok = lvKlasyfikacja;
                Odswiez();
            }
            popupKlasyfikacje.IsOpen = false;
        }

        void LvTabela_SelectionChanged(object sender, SelectionChangedEventArgs e)
        {
            if (lvTabela.SelectedItem is WierszTabeli wiersz)
            {
                lvTabela.SelectedItem = null;
                MessageBox.Show(this, wiersz.Druzyna.WypiszDruzyne(), wiersz.Druzyna.Nazwa);
            }
        }

        void LvTerminarz_SelectionChanged(object sender, SelectionChangedEventArgs e)
        {
            if (lvTerminarz.SelectedItem is Mecz mecz)
            {
                lvTerminarz.SelectedItem = null;
                MessageBox.Show(this, mecz.RaportMeczowy(), "Mecz");
            }
        }

        void LvWyniki_SelectionChanged(object sender, SelectionChangedEventArgs e)
        {
            if (lvWyniki.SelectedItem is Wynik wynik)
            {
                lvWyniki.SelectedItem = null;
                MessageBox.Show(this, wynik.DokladniejszyWynik(), "Wynik");
            }
        }
    }

    public record WierszTabeli(int Pozycja, Druzyna Druzyna)
    {
        public string Bramki => $"{Druzyna.GoleStrzelone}:{Druzyna.GoleStracone}";
        public string Bilans => Druzyna.BilansBramek > 0 ? $"+{Druzyna.BilansBramek}" : Druzyna.BilansBramek.ToString();
    }
}

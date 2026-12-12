using System.Windows;
using System.Windows.Controls;

namespace LigaPilkarska.Wpf
{
    public partial class DodajGola : Window
    {
        const string BrakAsysty = "(brak asysty)";

        public Gol? CreatedGoal { get; private set; }

        public DodajGola(List<Pilkarz> pilkarze)
        {
            InitializeComponent();

            TypGola.ItemsSource = Enum.GetValues<TypBramki>();
            Strzelec.ItemsSource = pilkarze;
            Asystent.ItemsSource = new List<object> { BrakAsysty }.Concat(pilkarze).ToList();
            Asystent.SelectedIndex = 0;
            TypGola.SelectedItem = TypBramki.zGry;
        }

        void WybranyTypBramki(object sender, SelectionChangedEventArgs e)
        {
            bool zGry = TypGola.SelectedItem is TypBramki typ && typ == TypBramki.zGry;
            Asystent.IsEnabled = zGry;
            if (!zGry)
            {
                Asystent.SelectedIndex = 0;
            }
        }

        void Btn_DodajBramke(object sender, RoutedEventArgs e)
        {
            if (TypGola.SelectedItem is not TypBramki typ)
            {
                Komunikaty.Blad(this, "Wybierz typ bramki.");
                return;
            }
            if (Strzelec.SelectedItem is not Pilkarz strzelec)
            {
                Komunikaty.Blad(this, "Wybierz strzelca bramki.");
                return;
            }
            if (!Komunikaty.SprobujOdczytacMinute(MinutaGola.Text, out int minuta))
            {
                Komunikaty.Blad(this, Komunikaty.BlednaMinuta);
                return;
            }

            var asystent = typ == TypBramki.zGry ? Asystent.SelectedItem as Pilkarz : null;
            if (asystent is not null && asystent.Equals(strzelec))
            {
                Komunikaty.Blad(this, "Strzelec nie może asystować sam sobie.");
                return;
            }

            CreatedGoal = new Gol(strzelec, asystent, minuta, typ);
            DialogResult = true;
        }
    }
}

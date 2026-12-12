using System.Text;
using LigaPilkarska;
using LigaPilkarska.Demo;

Console.OutputEncoding = Encoding.UTF8;

string sciezka = args.Length > 0 ? args[0] : "przykladowa-liga.xml";

var liga = DanePrzykladowe.UtworzLige();
liga.GenerujTerminarz();

(int Gospodarz, int Przyjezdny, int Widzowie)[] wyniki =
{
    (2, 1, 76500), (0, 0, 64200), (1, 3, 71800), (3, 0, 69900), (1, 1, 78300), (2, 2, 66100)
};

var rozegrane = liga.Terminarz.Take(wyniki.Length).ToList();
for (int i = 0; i < rozegrane.Count; i++)
{
    liga.DodajWynik(DanePrzykladowe.ZagrajMecz(rozegrane[i], wyniki[i].Gospodarz, wyniki[i].Przyjezdny, wyniki[i].Widzowie));
}

WidokKonsolowy.Tabela(liga);
WidokKonsolowy.Klasyfikacja(liga, RodzajKlasyfikacji.Bramki);
WidokKonsolowy.Klasyfikacja(liga, RodzajKlasyfikacji.Asysty);
WidokKonsolowy.Klasyfikacja(liga, RodzajKlasyfikacji.CzysteKonta);
WidokKonsolowy.Terminarz(liga);
WidokKonsolowy.Wyniki(liga);

liga.ZapisXml(sciezka);
Console.WriteLine($"Zapisano ligę do pliku: {Path.GetFullPath(sciezka)}");
Console.WriteLine();

var wczytana = Liga.OdczytXml(sciezka);
Console.WriteLine("Tabela po ponownym wczytaniu pliku:");
WidokKonsolowy.Tabela(wczytana);

using System.Globalization;

namespace LigaPilkarska
{
    public abstract class Osoba : IEquatable<Osoba>, ICloneable
    {
        public string Imie { get; set; } = "";
        public string Nazwisko { get; set; } = "";
        public DateTime DataUrodzenia { get; set; }

        public string KrotkieNazwisko => string.IsNullOrEmpty(Imie) ? Nazwisko : $"{Imie[0]}. {Nazwisko}";

        protected Osoba()
        {
        }

        protected Osoba(string imie, string nazwisko, DateTime dataUrodzenia)
        {
            Imie = imie;
            Nazwisko = nazwisko;
            DataUrodzenia = dataUrodzenia;
        }

        public int Wiek()
        {
            return Wiek(DateTime.Today);
        }

        public int Wiek(DateTime dzien)
        {
            int wiek = dzien.Year - DataUrodzenia.Year;
            if (DataUrodzenia.Date > dzien.Date.AddYears(-wiek))
            {
                wiek--;
            }
            return wiek;
        }

        public override string ToString()
        {
            return $"{Imie} {Nazwisko}, ur. {DataUrodzenia.ToString("dd.MM.yyyy", CultureInfo.InvariantCulture)} ({Wiek()} lat)";
        }

        public bool Equals(Osoba? other)
        {
            if (other is null)
            {
                return false;
            }
            if (ReferenceEquals(this, other))
            {
                return true;
            }
            return GetType() == other.GetType()
                && Imie == other.Imie
                && Nazwisko == other.Nazwisko
                && DataUrodzenia.Date == other.DataUrodzenia.Date;
        }

        public override bool Equals(object? obj)
        {
            return Equals(obj as Osoba);
        }

        public override int GetHashCode()
        {
            return HashCode.Combine(GetType(), Imie, Nazwisko, DataUrodzenia.Date);
        }

        public object Clone()
        {
            return MemberwiseClone();
        }

        internal string Klucz()
        {
            return $"{Imie}|{Nazwisko}|{DataUrodzenia.Date:yyyy-MM-dd}";
        }
    }
}

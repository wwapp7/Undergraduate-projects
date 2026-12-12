#include<stdio.h>
#include<stdbool.h>
#include<math.h>

void cw1_zadanie1()
{
	printf("Hello World!!!\n");
}

void cw1_zadanie2()
{
	int day, month, year;
	printf("Podaj date urodzenia (dd/MM/yyyy): ");
	if (scanf_s("%d/%d/%d", &day, &month, &year) < 3) {
		printf("Niepoprawne dane!\n");
		return;
	}
	printf("Urodziles sie w roku %d.", year);
}

void cw1_zadanie3()
{
	char imie[30] = "";
	char nazwisko[30] = "";
	printf("Podaj imie i nazwisko: ");
	scanf_s("%s %s", imie, (unsigned int)sizeof(imie), nazwisko, (unsigned int)sizeof(nazwisko));
	printf("Witaj %s %s.\n", imie, nazwisko);
}

void cw1_zadanie4()
{
	int n1, n2, n3, max;
	printf("Podaj 3 liczby: ");
	if (scanf_s("%d %d %d", &n1, &n2, &n3) < 3) {
		printf("Niepoprawne dane!\n");
		return;
	}
	max = n1;
	if (n2 > max) {
		max = n2;
	}
	if (n3 > max) {
		max = n3;
	}
	printf("max(%d,%d,%d)= %d", n1, n2, n3, max);
}

void cw1_zadanie5()
{
	float height;
	printf("Podaj wzrost: ");
	if (scanf_s("%f", &height) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}
	if (height < 160) {
		printf("Wzrost niski\n");
	}
	if (height >= 160 && height <= 180) {
		printf("Wzrost  redni\n");
	}
	printf("Wzrost wysoki");
}

bool czy_mezczyzna(char plec)
{
	if (plec == 'M') {
		return true;
	}
	else {
		return false;
	}
}


void cw1_zadanie6()
{
	char imie[30] = "";
	char plec;
	int  wiek;
	float wzrost;

	printf("Podaj imie: ");
	scanf_s("%s", imie, (unsigned int)sizeof(imie));
	printf("Podaj plec (M/K): ");
	fseek(stdin, 0, SEEK_END);
	if (scanf_s("%c", &plec, (unsigned int)sizeof(plec)) < 1 || (plec != 'M' && plec != 'K')) {
		printf("Niepoprawne dane!\n");
		return;
	}
	printf("Podaj wiek: ");
	if (scanf_s("%d", &wiek) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}
	printf("Podaj wzrost: ");
	if (scanf_s("%f", &wzrost) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}

	if (wzrost < 0 || wiek < 0) {
		printf("Niepoprawny wiek lub wzrost!\n");
	}

	if (czy_mezczyzna(plec)) {
		if (wzrost < 160) {
			printf("Witaj %s, jestes mezczyzna w wieku %d lat i masz wzrost niski", imie, wiek);
			return;
		}
		else if (wzrost >= 160 && wzrost <= 180) {
			printf("Witaj %s, jestes mezczyzna w wieku %d lat i masz wzrost sredni", imie, wiek);
			return;
		}
		else {
			printf("Witaj %s, jestes mezczyzna w wieku %d lat i masz wzrost wysoki", imie, wiek);
			return;
		}
	}
	else {
		if (wzrost < 160) {
			printf("Witaj %s, jestes kobieta w wieku %d lat i masz wzrost niski", imie, wiek);
			return;
		}
		else if (wzrost >= 160 && wzrost <= 180) {
			printf("Witaj %s, jestes kobieta w wieku %d lat i masz wzrost sredni", imie, wiek);
			return;
		}
		else {
			printf("Witaj %s, jestes kobieta w wieku %d lat i masz wzrost wysoki", imie, wiek);
			return;
		}
	}
}


bool jest_pozniej(int d1, int m1, int y1, int d2, int m2, int y2)
{
	if (y1 > y2) {
		return true;
	}
	else if (y2 > y1) {
		return false;
	}
	else {
		if (m1 > m2) {
			return true;
		}
		else if (m2 > m1) {
			return false;
		}
		else {
			if (d1 > d2) {
				return true;
			}
			else if (d2 > d1) {
				return false;
			}
			else {
				return false;
			}
		}
	}
}

bool czy_przestepny(int y)
{
	if ((y % 4 == 0 && y % 100 != 0) || (y % 400 == 0)) {
		return true;
	}
	return false;
}

bool czy_niepoprawne(int d1, int m1, int y1)
{
	if (m1 < 1 || m1 > 12) {
		return true;
	}
	else if ((m1 == 1 || m1 == 3 || m1 == 5 || m1 == 7 || m1 == 8 || m1 == 10 || m1 == 12) && (d1 < 1 || d1 > 31)) {
		return true;
	}
	else if ((m1 == 4 || m1 == 6 || m1 == 9 || m1 == 11) && (d1 < 1 || d1 > 31)) {
		return true;
	}
	else if (m1 == 2) {

		if (czy_przestepny(y1) && (d1 < 1 || d1 > 29)) {
			return true;
		}
		else if (d1 < 1 || d1 > 28) {
			return true;
		}
	}
	return false;
}

void cw1_zadanie_domowe_1()
{
	int d1, m1, y1, d2, m2, y2;
	printf("Podaj dwie daty (dd/MM/yyyy dd/MM/yyyy): ");

	if (scanf_s("%d/%d/%d %d/%d/%d", &d1, &m1, &y1, &d2, &m2, &y2) < 6) {
		printf("Niepoprawne dane!\n");
		return;
	}
	else if (czy_niepoprawne(d1, m1, y1) || czy_niepoprawne(d2, m2, y2)) {
		printf("Podane daty nie sa prawidlowe!\n");
		return;
	}
	else if (d1 == d2 && m1 == m2 && y1 == y2) {
		printf("Daty sa sobie rowne.\n");
		return;
	}
	else if (jest_pozniej(d1, m1, y1, d2, m2, y2)) {
		printf("Data %d/%d/%d jest wczesniejsza niz data %d/%d/%d", d2, m2, y2, d1, m1, y1);
	}
	else {
		printf("Data %d/%d/%d jest wczesniejsza niz data %d/%d/%d", d1, m1, y1, d2, m2, y2);
	}
}

void cw1_zadanie_domowe_2()
{
	float a, b, c, x1, x2, rzecz, zesp, d;
	printf("Podaj wspolczynniki rownania kwadratowego (a, b, c): ");

	if (scanf_s("%f %f %f", &a, &b, &c) < 3) {
		printf("Niepoprawne dane!\n");
		return;
	}

	d = (b * b) - (4 * a * c);

	if (d > 0) {
		x1 = (((-1) * b) - sqrt(d)) / (2 * a);
		x2 = (((-1) * b) + sqrt(d)) / (2 * a);
		printf("Pierwiastkami rownania kwadratowego sa: %f oraz %f", x1, x2);
	}
	else if (d < 0) {
		d = d * (-1);
		rzecz = ((-1) * b) / (2 * a);
		zesp = sqrt(d) / (2 * a);
		printf("Pierwiastkami rownania kwadratowego sa: %f + %fi oraz %f - %fi", rzecz, zesp, rzecz, zesp);
	}
	else {
		x1 = ((-1) * b) / (2 * a);
		printf("Pierwiastkiem rownania kwadratowego jest: %f", x1);
	}
}
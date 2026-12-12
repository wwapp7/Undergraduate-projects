#include<stdio.h>
#include<stdlib.h>
#include<conio.h>
#include "cwiczenia1.h"
#include "cwiczenia2.h"
#include "cwiczenia3.h"
#include "cwiczenia4.h"
#include "cwiczenia5.h"
#include "cwiczenia6.h"
#include "cwiczenia7.h"
#include "cwiczenia8.h"
#include "cwiczenia10.h"

#define LICZBA(t) ((int)(sizeof(t) / sizeof((t)[0])))

typedef struct {
	const char* nazwa;
	const char* opis;
	void (*funkcja)(void);
} Zadanie;

typedef struct {
	int numer;
	const char* temat;
	const Zadanie* zadania;
	int liczba_zadan;
} Cwiczenia;

static const Zadanie zadania1[] = {
	{ "Zadanie 1", "Hello World", cw1_zadanie1 },
	{ "Zadanie 2", "data urodzenia", cw1_zadanie2 },
	{ "Zadanie 3", "imie i nazwisko", cw1_zadanie3 },
	{ "Zadanie 4", "trzy liczby", cw1_zadanie4 },
	{ "Zadanie 5", "wzrost", cw1_zadanie5 },
	{ "Zadanie 6", "imie", cw1_zadanie6 },
	{ "Zadanie domowe 1", "porownanie dwoch dat", cw1_zadanie_domowe_1 },
	{ "Zadanie domowe 2", "rownanie kwadratowe", cw1_zadanie_domowe_2 }
};

static const Zadanie zadania2[] = {
	{ "Zadanie 1", "prostokat", cw2_zadanie1 },
	{ "Zadanie 2", "kalkulator", cw2_zadanie2 }
};

static const Zadanie zadania3[] = {
	{ "Zadanie 1", "liczba calkowita", cw3_zadanie1 },
	{ "Zadanie 2", "wprowadzanie liczb", cw3_zadanie2 },
	{ "Zadanie 3", "liczba", cw3_zadanie3 },
	{ "Zadanie 5", "losowanie liczb: suma, srednia, minimum, maksimum", cw3_zadanie5 }
};

static const Zadanie zadania4[] = {
	{ "Zadanie 1", "", cw4_zadanie1 },
	{ "Zadanie 2", "pierwiastki", cw4_zadanie2 },
	{ "Zadanie 3", "liczba n", cw4_zadanie3 },
	{ "Zetony", "gra w zetony", zetony }
};

static const Zadanie zadania5[] = {
	{ "Zadanie 1", "suma cyfr", cw5_zadanie1 },
	{ "Zadanie 2", "", cw5_zadanie2 },
	{ "Zadanie 3", "", cw5_zadanie3 },
	{ "Zadanie 4", "", cw5_zadanie4 },
	{ "Zadanie 5", "przyblizenie liczby pi", cw5_zadanie5 }
};

static const Zadanie zadania6[] = {
	{ "Zadanie 1", "tablice", cw6_zadanie1 },
	{ "Zadanie 2", "tablice", cw6_zadanie2 },
	{ "Zadanie 3", "tablice", cw6_zadanie3 },
	{ "Zadanie 4", "tablice", cw6_zadanie4 },
	{ "Zadanie 5", "tablice", cw6_zadanie5 }
};

static const Zadanie zadania7[] = {
	{ "Zadanie 2", "slad macierzy", cw7_zadanie2 },
	{ "Zadanie 3", "zliczanie wystapien liczby", cw7_zadanie3 },
	{ "Zadanie 4", "zamiana wierszy lub kolumn", cw7_zadanie4 },
	{ "Zadanie 5", "maksimum w kazdym wierszu", cw7_zadanie5 },
	{ "Zadanie 6", "transpozycja macierzy", cw7_zadanie6 },
	{ "Zadanie 7", "mnozenie macierzy przez wektor", cw7_zadanie7 },
	{ "Zadanie domowe", "zerowanie przekatnych", zadanie_domowe7 }
};

static const Zadanie zadania8[] = {
	{ "Zadanie 1", "szukanie znaku w zdaniu", cw8_zadanie1 },
	{ "Zadanie 2", "liczby zawierajace cyfre", cw8_zadanie2 },
	{ "Zadanie 3", "duze litery w zdaniu", cw8_zadanie3 },
	{ "Zadanie 4", "", cw8_zadanie4 },
	{ "Zadanie 5", "wyrazy w zdaniu", cw8_zadanie5 }
};

static const Zadanie zadania10[] = {
	{ "Zadanie 1", "calkowanie numeryczne", cw10_zadanie1 },
	{ "Zadanie 2", "punkty", cw10_zadanie2 }
};

static const Cwiczenia cwiczenia[] = {
	{ 1, "podstawy, warunki", zadania1, LICZBA(zadania1) },
	{ 2, "operacje na liczbach", zadania2, LICZBA(zadania2) },
	{ 3, "petle", zadania3, LICZBA(zadania3) },
	{ 4, "funkcje matematyczne", zadania4, LICZBA(zadania4) },
	{ 5, "funkcje i makra", zadania5, LICZBA(zadania5) },
	{ 6, "tablice", zadania6, LICZBA(zadania6) },
	{ 7, "macierze dynamiczne", zadania7, LICZBA(zadania7) },
	{ 8, "napisy", zadania8, LICZBA(zadania8) },
	{ 10, "metody numeryczne", zadania10, LICZBA(zadania10) }
};

static void wyczysc_linie(void)
{
	int c;
	while ((c = getchar()) != '\n' && c != EOF) {
	}
}

static int wczytaj_liczbe(int* wynik)
{
	int wczytane = scanf_s("%d", wynik);
	if (wczytane == EOF) {
		exit(0);
	}
	wyczysc_linie();
	return wczytane == 1;
}

static void czekaj_na_klawisz(void)
{
	printf("\n\nNacisnij dowolny klawisz, aby wrocic do menu...");
	if (_getch() == EOF) {
		exit(0);
	}
}

static void menu_cwiczen(const Cwiczenia* c)
{
	for (;;) {
		system("cls");
		printf("=== Cwiczenia %d: %s ===\n\n", c->numer, c->temat);
		for (int i = 0; i < c->liczba_zadan; i++) {
			const Zadanie* z = &c->zadania[i];
			if (z->opis[0] != '\0') {
				printf("  %d. %s - %s\n", i + 1, z->nazwa, z->opis);
			}
			else {
				printf("  %d. %s\n", i + 1, z->nazwa);
			}
		}
		printf("\n  0. Powrot\n\nWybierz zadanie: ");

		int wybor;
		if (!wczytaj_liczbe(&wybor) || wybor < 0 || wybor > c->liczba_zadan) {
			printf("Niepoprawny wybor!");
			czekaj_na_klawisz();
			continue;
		}
		if (wybor == 0) {
			return;
		}

		const Zadanie* z = &c->zadania[wybor - 1];
		system("cls");
		printf("=== Cwiczenia %d, %s ===\n\n", c->numer, z->nazwa);
		z->funkcja();
		czekaj_na_klawisz();
	}
}

int main(void)
{
	for (;;) {
		system("cls");
		printf("=== Cwiczenia z programowania w C ===\n\n");
		for (int i = 0; i < LICZBA(cwiczenia); i++) {
			printf("  %2d. Cwiczenia %d - %s\n", cwiczenia[i].numer, cwiczenia[i].numer, cwiczenia[i].temat);
		}
		printf("\n   0. Wyjscie\n\nPodaj numer cwiczen: ");

		int wybor;
		if (!wczytaj_liczbe(&wybor)) {
			printf("Niepoprawny wybor!");
			czekaj_na_klawisz();
			continue;
		}
		if (wybor == 0) {
			return 0;
		}

		const Cwiczenia* wybrane = NULL;
		for (int i = 0; i < LICZBA(cwiczenia); i++) {
			if (cwiczenia[i].numer == wybor) {
				wybrane = &cwiczenia[i];
			}
		}
		if (wybrane == NULL) {
			printf("Nie ma cwiczen o numerze %d!", wybor);
			czekaj_na_klawisz();
			continue;
		}

		menu_cwiczen(wybrane);
	}
}

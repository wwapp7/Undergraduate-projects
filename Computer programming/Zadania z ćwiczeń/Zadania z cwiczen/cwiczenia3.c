#include<stdio.h>
#include<limits.h>
#include<time.h>
#include<stdlib.h>

int czy_podzielna(int a)
{
	return a % 3 == 0 || a % 5 == 0;
}

void cw3_zadanie1()
{
	int liczba;
	printf("Podaj liczbe calkowita: ");
	if (scanf_s("%d", &liczba) < 1) {
		printf("Niepoprawne dane!\n");
	}
	if (czy_podzielna(liczba)) {
		printf("Liczba %d jest podzielna przez 5 lub 3", liczba);
	}
	else {
		printf("Liczba %d jest podzielna przez 5 lub 3", liczba);
	}
}

void cw3_zadanie2()
{
	int suma = 0;
	int number;
	float ilosc = 0;
	do {
		printf("Podaj nsatepna liczbe (jezeli nie chcesz juz wprowadzac liczby wpisz ""0"": ");
		if (scanf_s("%d", &number) < 1) {
			printf("Niepoprawne dane!\n");
			return;
		}
		else {
			if (czy_podzielna(number)) {
				suma += number;
				ilosc += 1;
			}
		}
	} while (number != 0);
	printf("Suma: %d Srednia: %f", suma, (float)suma / (ilosc - 1));
}

void cw3_zadanie3()
{
	int liczba;
	int jedynka = 1;
	printf("Podaj liczbe: ");
	if (scanf_s("%d", &liczba) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}
	while (jedynka < liczba) {
		jedynka <<= 1;
	}
	if (jedynka == liczba) {
		printf("Liczba %d jest potega 2", liczba);
	}
	else {
		printf("Liczba %d nie jest potega 2", liczba);
	}


}

void cw3_zadanie5()
{
	int n, suma = 0, maks = INT_MIN, min = INT_MAX;
	printf("Podaj ile liczb ma zostac wylosowanych: ");
	if (scanf_s("%d", &n) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}
	srand((unsigned int)time(0));
	for (int i = 0; i < n; i++) {
		int num = ((rand() % 101) - 50);
		suma += num;
		if (num < min) {
			min = num;
		}
		if (num > maks) {
			maks = num;
		}
	}
	printf("Suma: %d Srednia: %f Minimum %d Maksimum %d", suma, (float)suma / n, min, maks);
}
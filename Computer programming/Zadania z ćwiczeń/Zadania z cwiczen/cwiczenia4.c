#include<stdlib.h>
#include<stdio.h>
#include<time.h>
#include<math.h>

double losuj_liczby(long n)
{
	long m = 0;
	srand((unsigned int)time(0));
	for (int i = 0; i < n; i++) {
		double x = (double)rand() / RAND_MAX;
		double y = (double)rand() / RAND_MAX;
		if (x * x + y * y <= 1) {
			m += 1;
		}
	}
	return m;
}

void cw4_zadanie1()
{
	long n = 10;
	double m, pi;
	while (n <= 10000) {
		m = losuj_liczby(n);
		pi = (double)4 * (m / n);
		printf("%f\n", pi);
		n *= 10;
	}

}

double pomocnicza(double a, double dok)
{
	double x = 1, y;
	while (x * x < a) { x += 1; }
	do {
		y = x;
		x = 0.5 * (x + a / x);
	} while (fabs(x - y) > dok);
	return x;
}

void cw4_zadanie2() {
	for (double i = 1; i <= 100; i++) {
		printf("sqrt(%f): %f\n", i, pomocnicza(i, 0.0001));
	}
}

int suma_cyfr_liczby(long n)
{
	int suma = 0;
	while (n > 0) {
		suma += n % 10;
		n /= 10;
	}
	return suma;
}

void cw4_zadanie3()
{
	long n;
	printf("Podaj liczbe n: ");
	if (scanf_s("%d", &n) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}
	printf("Suma cyfr liczby %d to: %d", n, suma_cyfr_liczby(n));
}

void zetony()
{
	int zetony = 10;
	int num, guess;
	srand((unsigned int)time(0));
	while (zetony > 0 && zetony <= 25) {
		num = rand() % 6;
		printf("Podaj liczba od 1 do 5: ");
		if (scanf_s("%d", &guess) < 1) {
			printf("Niepoprawne dane!\n");
			return;
		}
		if (guess == num) {
			zetony += 2;
			printf("Trafiles! Masz %d zetonow\n", zetony);
		}
		else {
			zetony -= 1;
			printf("Nie trafiles! Masz %d zetonow\n", zetony);
		}
	}
	if (zetony == 0) {
		printf("Koniec gry. Przegrales.\n");
		return;
	}
	printf("Koniec gry. Wygrales.\n");
}

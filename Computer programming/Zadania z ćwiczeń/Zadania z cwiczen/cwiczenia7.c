#include<stdlib.h>
#include<stdio.h>
#include<time.h>
#include<limits.h>
#include "cwiczenia5.h"
#include "cwiczenia6.h"

int** allocate_matrix(int n, int m)
{
	int** a = malloc(n * sizeof(*a));
	if (a == NULL) { return NULL; }
	for (int i = 0; i < n; i++) {
		a[i] = malloc(m * sizeof(**a));
		if (a[i] == NULL) {
			for (int j = 0; j < i; j++) {
				free(a[j]);
			}
			free(a);
			a = NULL;
			return NULL;
		}
	}
	return a;
}

void free_matrix(int** a, int n, int m)
{
	for (int i = 0; i < n; i++) {
		free(a[i]);
	}
	free(a);
	a = NULL;
}

void fill_matrix(int** a, int n, int m, int start, int end)
{
	srand((unsigned int)time(0));
	for (int i = 0; i < n; i++) {
		for (int j = 0; j < m; j++) {
			a[i][j] = (rand() % (end - start + 1)) + start;
		}
	}
}

void print_matrix(int** a, int n, int m)
{
	for (int i = 0; i < n; i++) {
		for (int j = 0; j < m; j++) {
			printf("%4d", a[i][j]);
		}
		printf("\n");
	}
	printf("\n");
}

int trace(int** a, int n)
{
	int trace = 0;
	for (int i = 0; i < n; i++) {
		trace += a[i][i];
	}
	return trace;
}

void cw7_zadanie2()
{
	int n;
	printf("Podaj liczbe kolumn i wierszy: ");
	if (scanf_s("%d", &n) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}
	int** a = allocate_matrix(n, n);
	fill_matrix(a, n, n, -25, 25);
	print_matrix(a, n, n);
	printf("%d", trace(a, n));
	free_matrix(a, n, n);
}

int count(int** a, int n, int m, int num)
{
	int count = 0;
	for (int i = 0; i < n; i++) {
		for (int j = 0; j < m; j++) {
			if (a[i][j] == num) {
				count += 1;
			}
		}
	}
	return count;
}

void cw7_zadanie3()
{
	int n, m, num;
	printf("Podaj liczbe kolumn i wierszy: ");
	if (scanf_s("%d %d", &n, &m) < 2) {
		printf("Niepoprawne dane!\n");
		return;
	}
	printf("Podaj szukana liczbe (-5,5): ");
	if (scanf_s("%d", &num) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}
	int** a = allocate_matrix(n, m);
	fill_matrix(a, n, m, -5, 5);
	print_matrix(a, n, m);
	printf("%d", count(a, n, m, num));
	free_matrix(a, n, m);
}

void change_rows(int** a, int r1, int r2, int m)
{
	for (int i = 0; i < m; i++) {
		SWAP(a[r1][i], a[r2][i]);
	}
}

void change_columns(int** a, int c1, int c2, int n)
{
	for (int i = 0; i < n; i++) {
		SWAP(a[i][c1], a[i][c2]);
	}
}

void cw7_zadanie4()
{
	int n, m;
	char zamiana;
	int num1, num2;
	printf("Podaj liczbe kolumn i wierszy: ");
	if (scanf_s("%d %d", &n, &m) < 2) {
		printf("Niepoprawne dane!\n");
		return;
	}
	int** a = allocate_matrix(n, m);
	fill_matrix(a, n, m, -25, 25);
	printf("Podaj czy chcesz zamienic wiersze czy kolumny (W, K): ");
	fseek(stdin, 0, SEEK_END);
	if (scanf_s("%c", &zamiana, (unsigned int)sizeof(zamiana)) < 1 || (zamiana != 'W' && zamiana != 'K')) {
		printf("Niepoprawne dane!\n");
		free_matrix(a, n, m);
		return;
	}
	system("cls");
	print_matrix(a, n, m);
	switch (zamiana)
	{
	case 'W':
		printf("Podaj numery wierszy ktore chcesz zamienic: ");
		if (scanf_s("%d %d", &num1, &num2) < 2) {
			printf("Niepoprawne dane!\n");
			free_matrix(a, n, m);
			return;
		}
		if (num1 < 0 || num1 >= n || num2 < 0 || num2 >= n) {
			printf("Numery wierszy musza byc z przedzialu 0-%d!\n", n - 1);
			free_matrix(a, n, m);
			return;
		}
		if (num1 != num2) {
			change_rows(a, num1, num2, m);
		}
		print_matrix(a, n, m);
		free_matrix(a, n, m);
		break;
	case 'K':
		printf("Podaj numery kolumn ktore chcesz zamienic: ");
		if (scanf_s("%d %d", &num1, &num2) < 2) {
			printf("Niepoprawne dane!\n");
			free_matrix(a, n, m);
			return;
		}
		if (num1 < 0 || num1 >= m || num2 < 0 || num2 >= m) {
			printf("Numery kolumn musza byc z przedzialu 0-%d!\n", m - 1);
			free_matrix(a, n, m);
			return;
		}
		if (num1 != num2) {
			change_columns(a, num1, num2, n);
		}
		print_matrix(a, n, m);
		free_matrix(a, n, m);
		break;
	}
}

struct mr {
	int index_c;
	int maxr;
};

struct mr maxr(int** a, int n, int m)
{
	struct mr r;
	r.maxr = INT_MIN;
	for (int i = 0; i < m; i++) {
		if (a[n][i] > r.maxr) {
			r.maxr = a[n][i];
			r.index_c = i;
		}
	}
	return r;
}

void cw7_zadanie5()
{
	int n, m;
	printf("Podaj liczbe kolumn i wierszy: ");
	if (scanf_s("%d %d", &n, &m) < 2) {
		printf("Niepoprawne dane!\n");
		return;
	}
	int** a = allocate_matrix(n, m);
	fill_matrix(a, n, m, -25, 25);
	print_matrix(a, n, m);
	for (int i = 0; i < n; i++) {
		struct mr r = maxr(a, i, m);
		printf("%d, %d, %d\n", i, r.index_c, r.maxr);
	}
	free_matrix(a, n, m);
}

void transposition(int** a, int n)
{
	for (int i = 0; i < n; i++) {
		for (int j = i + 1; j < n; j++) {
			SWAP(a[i][j], a[j][i]);
		}
	}
}

void cw7_zadanie6()
{
	int n;
	printf("Podaj liczbe kolumn i wierszy: ");
	if (scanf_s("%d", &n) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}
	int** a = allocate_matrix(n, n);
	fill_matrix(a, n, n, -25, 25);
	print_matrix(a, n, n);
	transposition(a, n);
	print_matrix(a, n, n);
	free_matrix(a, n, n);
}

void vector_multiplied(int** a, int n, int m, int** b, int** wynik)
{
	for (int i = 0; i < n; i++) {
		int suma = 0;
		for (int j = 0; j < m; j++) {
			suma += a[i][j] * b[j][0];
		}
		wynik[i][0] = suma;
	}
}

void cw7_zadanie7() 
{
	int n, m;
	printf("Podaj liczbe kolumn i wierszy: ");
	if (scanf_s("%d %d", &n, &m) < 2) {
		printf("Niepoprawne dane!\n");
		return;
	}
	int** a = allocate_matrix(n, m);
	int** b = allocate_matrix(m, 1);
	fill_matrix(a, n, m, -25, 25);
	fill_matrix(b, m, 1, -25, 25);
	print_matrix(a, n, m);
	print_matrix(b, m, 1);
	int** wynik = allocate_matrix(n, 1);
	vector_multiplied(a, n, m, b, wynik);
	print_matrix(wynik, n, 1);
	free_matrix(a, n, m);
	free_matrix(b, m, 1);
	free_matrix(wynik, n, 1);
}

void zerowanie_przekatnych(int** a, int n)
{
	int j = 0;
	for (int i = 0; i < n; i++) {
		a[i][j] = 0;
		a[i][n - 1 - j] = 0;
		j++;
	}
}

void zadanie_domowe7()
{
	int n;
	printf("Podaj liczbe kolumn i wierszy: ");
	if (scanf_s("%d", &n) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}
	int** a = allocate_matrix(n, n);
	fill_matrix(a, n, n, -25, 25);
	print_matrix(a, n, n);
	zerowanie_przekatnych(a, n);
	print_matrix(a, n, n);
	free_matrix(a, n, n);
}
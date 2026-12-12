#include<stdio.h>
#include<stdlib.h>
#include<time.h>
#include<math.h>
#define SWAP(x,y) {x^=y; y^=x; x^=y;}
#define MAX 100

int suma_cyfr(long long x) 
{
	char s[100] = "";
	int result = 0;
	int n = sprintf_s(s, (unsigned int)sizeof(s), "%lld", x);
	for (int i = 0; i < n; i++) {
		result += s[i] - '0';
	}
	return result;
}

void cw5_zadanie1()
{
	for (long long i = 12345; i < 10e6; i += 2000) {
		printf("Suma liczby %lld to: %d\n", i, suma_cyfr(i));
	}
}

int liczba_wystapien(int a[], int n, int szukana)
{
	int ilosc = 0;
	for (int i = 0; i < n; i++) {
		if (a[i] == szukana) {
			ilosc += 1;
		}
		else {
			continue;
		}
	}
	return ilosc;
}

void cw5_zadanie2()
{
	int a[] = {18, 3, 5, 29, 3, 18, 6, 9, 32, 3, 9, 9, 9, 23, 3, 18, 21, 6, 7, 7, 1, 2, 6, 5, 4, 8, 9, 9, 1, 9, 23};
	int liczba;
	int n = sizeof(a) / sizeof(a[0]);
	printf("Podaj liczbe: ");
	if (scanf_s("%d", &liczba) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}
	printf("Ilosc wystapien liczby %d to: %d", liczba, liczba_wystapien(a, n, liczba));
}

void bubble_sort(int a[], int n)
{
	for (int i = 0; i < n-1; i++) {
		for (int j = n - 1; j > i; j--) {
			if (a[j] < a[j - 1]) {
				SWAP(a[j], a[j - 1]);
			}
		}
	}
}

void cw5_zadanie3()
{
	int a[MAX];
	int n = sizeof(a) / sizeof(0);
	srand((unsigned int)time(0));
	for (int i = 0; i < n; i++) {
		a[i] = rand();
	}
	bubble_sort(a, n);
	for (int i = 0; i < n; i++) {
		printf("%d ", a[i]);
	}
}

int nwd(int a, int b)
{
	if (b == 0) {
		return a;
	}
	else {
		nwd(b, a % b);
	}
}

int arr[MAX][MAX];

void cw5_zadanie4()
{
	int liczba;
	printf("Podaj liczbe: ");
	if (scanf_s("%d", &liczba) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}
	srand((unsigned int)time(0));
	for (int i = 0; i < MAX; i++) {
		for (int j = 0; j < MAX; j++) {
			arr[i][j] = rand();
			if (nwd(arr[i][j], liczba) == 1) {
				printf("%d ", arr[i][j]);
			}
			else {
				continue;
			}
		}
	}

}

float pi(float eps)
{
	float x = sqrt(2);
	float last_value = (float)x / 2;
	while (last_value - (last_value * sqrt(2 + x))  > eps) {
		last_value = (float)(last_value * sqrt(2 + x) / 2);
		x = (float)sqrt(2 + x);
	}
	return (float)2 / pow(last_value, -1);
}

void cw5_zadanie5()
{
	float epsilon;
	printf("Podaj epsilon: ");
	if (scanf_s("%f", &epsilon) < 1) {
		printf("Niepoprawne dane!\n");
		return;
	}
	printf("%f", pi(epsilon));
}

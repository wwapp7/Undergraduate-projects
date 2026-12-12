#include "cwiczenia5.h"
#include<stdlib.h>
#include<stdio.h>
#include<time.h>
#include<limits.h>

void sortowanie(int a[], int n)
{
	for (int i = 0; i < n - 1; i++) {
		int k = i;
		for (int j = i + 1; j < n; j++) {
			if (a[j] < a[k]) {
				SWAP(a[j], a[k]);
			}
		}
	}
}

void cw6_zadanie1()
{
	int a[60], b = 0;
	int n = sizeof(a) / sizeof(0);
	srand((unsigned int)time(0));
	for (int i = 0; i < n; i++) {
		a[i] = rand() % 121 - 60;
		printf("%d ", a[i]);
	}
	printf("\n");
	sortowanie(a, n);
	for (int j = 0; j < n; j++) {
		printf("%d ", a[j]);
	}
}

int max3(int a[], int n)
{
	int max3 = INT_MIN;
	for (int i = 0; i < n; i++) {
		if (a[i] % 3 == 0 && a[i] > max3) {
			max3 = a[i];
		}
	}
	return max3;
}

void cw6_zadanie2()
{
	int a[60], b = 0;
	int n = sizeof(a) / sizeof(0);
	srand((unsigned int)time(0));
	for (int i = 0; i < n; i++) {
		a[i] = rand() % 121 - 60;
		printf("%d ", a[i]);
	}
	printf("\n");
	printf("%d", max3(a, n));
}

void szachowanica(int a[][10], int n)
{
	for (int i = 0; i < n; i++) {
		for (int j = 0; j < n; j++) {
			if ((i + j) % 2 == 0) {
				a[i][j] = 0;
			}
			else { a[i][j] = 1; }
		}
	}
}

void cw6_zadanie3()
{
	int a[10][10];
	szachowanica(a, 10);
	for (int i = 0; i < 10; i++) {
		for (int j = 0; j < 10; j++) {
			printf("%3d ", a[i][j]);
		}
		printf("\n");
	}
}

void cw6_zadanie4()
{
	int a[5][10], n = 5, m = 10;
	srand((unsigned int)time(0));
	for (int i = 0; i < n; i++) {
		for (int j = 0; j < m; j++) {
			a[i][j] = rand() % 51 - 25;
			printf("%3d ", a[i][j]);
		}
		printf("\n");
	}
	for (int i = 0; i < n; i++) {
		sortowanie(a[i], 10);
	}
	printf("\n");
	for (int i = 0; i < n; i++) {
		for (int j = 0; j < m; j++) {
			printf("%3d ", a[i][j]);
		}
		printf("\n");
	}
}

struct ans {
	int maxx;
	int index_y;
};

struct ans maxx(int a[], int n)
{
	struct ans r;
	r.maxx = INT_MIN;
	for (int i = 0; i < n; i++) {
		if (a[i] > r.maxx) {
			r.maxx = a[i];
			r.index_y = i;
		}
	}
	return r;
}

void cw6_zadanie5()
{
	int a[5][10], n = 5, m = 10;
	srand((unsigned int)time(0));
	for (int i = 0; i < n; i++) {
		for (int j = 0; j < m; j++) {
			a[i][j] = rand() % 51 - 25;
			printf("%3d ", a[i][j]);
		}
		printf("\n");
	}
	for (int i = 0; i < n; i++) {
		struct ans r = maxx(a[i], 10);
		printf("%d, %d, %d\n", i, r.index_y, r.maxx);
	}
}
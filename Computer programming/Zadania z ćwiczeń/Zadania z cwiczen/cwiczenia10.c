#include<stdio.h>
#include<stdlib.h>
#include<time.h>
#include<math.h>

typedef unsigned int uint;

typedef struct {
	double x;
	double y;
} Point;

typedef struct {
	int czy_trojkat;
	int maxo;
} trojkaty;

double f(double x)
{
	return cos(x);
}

double g(double x)
{
	return x * x + 1;
}

double metoda_trapezow(double (*f)(double), double lb, double ub, short n)
{
	double h = (ub - lb) / n;
	double s = 0, x0 = lb;
	for (int i = 0; i < n; i++) {
		s += (f(x0) + f(x0 + h)) * h;
		x0 += h;
	}
	return s / 2;
}

void cw10_zadanie1()
{
	int n = 100;
	double lb = 0, ub = 1;
	printf("MT(f,[%f, %f]) = %f\n", lb, ub, metoda_trapezow(f, lb, ub, n));
	lb = 1;
	ub = 5;
	printf("MT(f,[%f, %f]) = %f\n", lb, ub, metoda_trapezow(f, lb, ub, n));
}

double odleglosc(Point p1, Point p2)
{
	return sqrt((p1.x - p2.x) * (p1.x - p2.x) + (p1.y - p2.y) * (p1.y - p2.y));
}

trojkaty czy_trojkat(double o[]) {
	trojkaty tr;
	if (o[0] > o[1]) {
		if (o[0] > o[2]) {
			if (o[0] < o[1] + o[2]) {
				tr.czy_trojkat = 1;
				tr.maxo = 0;
			}
			tr.czy_trojkat = 0;
		}
		if (o[2] < o[1] + o[0]) {
			tr.czy_trojkat = 1;
			tr.maxo = 2;
		}
		else {
			tr.czy_trojkat = 0;
		}
	}
	else {
		if (o[1] > o[2]) {
			if (o[1] < o[0] + o[2]) {
				tr.czy_trojkat = 1;
				tr.maxo = 1;
			}
			else {
				tr.czy_trojkat = 0;
			}
		}
		if (o[2] < o[1] + o[0]) {
			tr.czy_trojkat = 1;
			tr.maxo = 2;
		}
		else {
			tr.czy_trojkat = 0;
		}
	}
	return tr;
}

void cw10_zadanie2()
{
	Point trojkat[3] = { {0,0}, {0,3}, {5,0} };
	double margine = 0.1;
	double o1 = odleglosc(trojkat[0], trojkat[1]);
	double o2 = odleglosc(trojkat[1], trojkat[2]);
	double o3 = odleglosc(trojkat[0], trojkat[2]);
	double odleglosci[] = { o1, o2, o3 };
	for (int i = 0; i < 3; i++) {
		printf("(%f,%f) ", trojkat[i].x, trojkat[i].y);
	}
	printf("\n");
	trojkaty tr = czy_trojkat(odleglosci);
	if (tr.czy_trojkat == 0) {
		printf("To nie jest trojkat\n");
		return;
	}
	else {
		if (tr.maxo == 0) {
			if (odleglosci[0] * odleglosci[0] - (odleglosci[1] * odleglosci[1] + odleglosci[2] * odleglosci[2]) < margine) {
				printf("To jest trojkat prostokatny");
			}
			else {
				printf("To jest trojkat nieprostokatny");
			}
		}
		else if (tr.maxo == 1) {
			if (odleglosci[1] * odleglosci[1] - (odleglosci[0] * odleglosci[0] + odleglosci[2] * odleglosci[2]) < margine) {
				printf("To jest trojkat prostokatny");
			}
			else {
				printf("To jest trojkat nieprostokatny");
			}
		}
		else {
			if (odleglosci[2] * odleglosci[2] - (odleglosci[1] * odleglosci[1] + odleglosci[0] * odleglosci[0]) < margine) {
				printf("To jest trojkat prostokatny");
			}
			else {
				printf("To jest trojkat nieprostokatny");
			}
		}
	}
}
#include<stdio.h>

void cw2_zadanie1()
{
    float a, b, pole;
    printf("Podaj boki prostokata: ");
    scanf_s("%f %f", &a, &b);
    pole = a * b;
    if (a == b) {
        printf("Pole kwadratu wynosi %f", pole);
    }
    printf("Pole prostokata wynosi %f", pole);
}

void cw2_zadanie2()
{
    float a, b, wynik;
    char oper;
    printf("Podaj dzialanie na dwoch liczbach w postaci liczba a operator liczba b: ");
    if (scanf_s("%f %c %f", &a, &oper, (unsigned int)sizeof(oper), &b) < 3) {
        printf("Niepoprawne dane! \n");
        return;
    }
    switch (oper)
    {
    case '+':
        wynik = a + b;
        printf("%f %c %f = %f", a, oper, b, wynik);
        break;
    case '-':
        wynik = a - b;
        printf("%f %c %f = %f", a, oper, b, wynik);
        break;
    case '*':
        wynik = a * b;
        printf("%f %c %f = %f", a, oper, b, wynik);
        break;
    case '/':
        if (b == 0) {
            printf("Nie dziel przez 0!\n");
            break;
        }
        wynik = a / b;
        printf("%f %c %f = %f", a, oper, b, wynik);
        break;
    }
}
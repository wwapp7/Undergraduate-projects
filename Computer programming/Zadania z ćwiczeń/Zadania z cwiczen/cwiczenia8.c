#include<stdio.h>
#include<ctype.h>
#include<string.h>
#include<stdlib.h>
#include<time.h>

int find_char(char* s, char c)
{
	for (int i = 0; s[i] != '\0'; i++) {
		if (s[i] == c) {
			return i + 1;
		}
	}
	return -1;
}

void cw8_zadanie1()
{
	char s[200] = "";
	fseek(stdin, 0, SEEK_END);
	printf("Podaj zdanie: ");
	gets_s(s, sizeof(s));
	printf("Podaj znak: ");
	char c = getchar();
	int p = find_char(s, c);
	if (p > -1) {
		printf("Znak %c znajduje sie na pozycji %d", c, p);
	}
	else {
		printf("Zdanie nie zawiera szukanego znaku");
	}
}

void liczba_z_cyfra(int* a, int n, int b)
{
	char s[40] = "";
	for (int i = 0; i < n; i++) {
		sprintf_s(s, sizeof(s), "%d", a[i]);
		if (find_char(s, b + '0') > -1) {
			printf("%d\n", a[i]);
		}
	}
}

void cw8_zadanie2()
{
	int a[] = { 123, 234, 0 , 1, 2, 334563, 9842775028, 1234567890};
	int n = sizeof(a) / sizeof(a[0]);
	srand((unsigned int)time(0));
	int b = rand() % 10;
	printf("%d\n", b);
	liczba_z_cyfra(a, n, b);
	
}

int zdanie(char* s)
{
	int count = 0;
	for (int i = 0; s[i] != '\0'; i++) {
		if (isupper(s[i])) { ++count; }
	}
	return count;
}

void cw8_zadanie3()
{
	char* s = " AAA a  afaefaef BB";
	printf("Liczba duzych liter w zdaniu %d", zdanie(s));
}

int palindrom(char* s)
{
	int n = (int)strlen(s), m = n / 2;
	for (int i = 0; i < m; i++) {
		if (s[i] != s[n - 1 - i]) {
			return 0;
		}
	}
	return 1;
}

void cw8_zadanie4()
{
	char* slowa[] = { "anna", "kajak", "blok" };
	int n = sizeof(slowa) / sizeof(slowa[0]);
	for (int i = 0; i < n; i++) {
		if (palindrom(slowa[i])) {
			printf("%s\n", slowa[i]);
		}
	}
}

void wyrazy_w_zdaniu(char* s)
{
	char* seps = " ,.\"", * str2 = "";
	char* str = strtok_s(s, seps, &str2);
	while (str != NULL) {
		int n = fprintf(stdout, "%s\n", str);
		str = strtok_s(NULL, seps, &str2);
	};
}

void cw8_zadanie5()
{
	char buf[] = "Oxford was first settled by the Anglo-Saxons and was initially known as Oxenaforda, meaning \"ford of the oxen\".";
	wyrazy_w_zdaniu(buf);
}

int najczestsza_litera(char* s)
{
	int m = -1, k = 0;
	int n = strlen(s);
	while (s[k] != '\0' && !isalpha(s[k])) {
		++k;
	}
	if (s[k] == '\0') {
		return -1;
	}
	char maxc = s[k];
	for (int i = 0; s[i] != '\0'; i++) {
		if (!isalpha(s[i])) { continue; }
		int l = 1;
		for (int j = i + 1; s[j] != '\0'; j++) {
			if (s[i] == s[j]) { l++; }
		}
		if (l > m) {
			m = l;
			maxc = s[i];
		}
	}
	return maxc;
}

void cw8_zadanie6()
{

}
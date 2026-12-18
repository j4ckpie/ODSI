/* raport.c - celowo bledny program do laboratorium 11 (wariant C). Nie wzoruj sie na nim. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* Zwraca nowy napis "Raport: <nazwa>" utworzony na stercie. */
static char *naglowek(const char *nazwa)
{
    int dlugosc = strlen("Raport: ") + strlen(nazwa);
    char *wynik = malloc(dlugosc);

    strcpy(wynik, "Raport: ");
    strcat(wynik, nazwa);
    return wynik;
}

int main(int argc, char *argv[])
{
    char *tytul;

    if (argc != 2) {
        printf("Uzycie: %s NAZWA\n", argv[0]);
        return 2;
    }
    tytul = naglowek(argv[1]);
    printf("%s\n", tytul);
    free(tytul);
    printf("Dlugosc tytulu: %zu\n", strlen(tytul));
    return 0;
}

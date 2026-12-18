/* raport_poprawiony.c - kopia raport.c do naprawy (B, zadanie 3). Miejsc do poprawy nie oznaczono: wskaza je ASan i ostrzezenia. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

/* Zwraca nowy napis "Raport: <nazwa>" utworzony na stercie. */
static char *naglowek(const char *nazwa)
{
    /* +1 na terminator NUL: bez niego strcat zapisuje bajt poza przydzial (heap-buffer-overflow).
     * size_t zamiast int, bo strlen zwraca size_t (ostrzezenie -Wconversion). */
    size_t dlugosc = strlen("Raport: ") + strlen(nazwa) + 1;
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
    /* strlen przed free: odczyt po zwolnieniu pamieci to use-after-free. */
    printf("Dlugosc tytulu: %zu\n", strlen(tytul));
    free(tytul);
    return 0;
}
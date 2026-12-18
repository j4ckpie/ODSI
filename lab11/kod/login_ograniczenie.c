/* login_ograniczenie.c - naprawa 2 programu login.c: kopiowanie z ograniczeniem dlugosci.
 * Uzupelnij miejsce TODO (B, zadanie 1, krok 3). Reszta programu jest gotowa. */
#include <stdbool.h>
#include <stdio.h>
#include <string.h>

struct sesja {
    char haslo[8];
    char zalogowany;
};

int main(int argc, char *argv[])
{
    struct sesja s;
    int n;
    bool obciete;

    if (argc != 2) {
        printf("Uzycie: %s HASLO\n", argv[0]);
        return 2;
    }
    s.zalogowany = 'n';
    /* snprintf zapisze najwyzej sizeof s.haslo bajtow razem z NUL i zawsze zakonczy napis NUL.
     * Zwraca dlugosc, jaka mialby PELNY napis (bez NUL), albo wartosc ujemna przy bledzie. */
    n = snprintf(s.haslo, sizeof s.haslo, "%s", argv[1]);
    /* 1.3b: snprintf zwraca dlugosc PELNEGO napisu bez NUL; obciecie, gdy n >= pojemnosc.
     * Najpierw wykluczamy blad n < 0, dopiero potem bezpiecznie rzutujemy n do size_t. */
    obciete = n < 0 || (size_t)n >= sizeof s.haslo;
    if (obciete) {
        printf("Bledne haslo (za dlugie, obciete)\n");
        return 1;
    }
    if (strcmp(s.haslo, "tajne") == 0) {
        s.zalogowany = 't';
    }
    printf(s.zalogowany == 't' ? "Poprawne haslo, witamy\n" : "Bledne haslo\n");
    return 0;
}
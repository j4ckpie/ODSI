/* login_odrzucenie.c - naprawa 1 programu login.c: haslo, ktore nie miesci sie w buforze, jest odrzucane.
 * Uzupelnij miejsce TODO (B, zadanie 1, krok 3). Reszta programu jest gotowa. */
#include <stdio.h>
#include <string.h>

struct sesja {
    char haslo[8];
    char zalogowany;
};

int main(int argc, char *argv[])
{
    struct sesja s;
    size_t dlugosc;

    /* Bez tej kontroli argv[1] jest wskaznikiem NULL (wejscie "brak argumentu" z kroku 1). */
    if (argc != 2) {
        printf("Uzycie: %s HASLO\n", argv[0]);
        return 2;
    }
    dlugosc = strlen(argv[1]);
    /* 1.3a: haslo RAZEM z NUL musi zmiescic sie w tablicy 8 B, czyli dlugosc najwyzej 7.
     * strlen nie liczy NUL, wiec odrzucamy, gdy dlugosc >= sizeof s.haslo (8). */
    if (dlugosc >= sizeof s.haslo) {
        printf("Haslo za dlugie\n");
        return 1;
    }
    s.zalogowany = 'n';
    /* Kopiujemy dlugosc + 1 bajtow: znaki hasla i NUL. Po kontroli powyzej mieszcza sie w tablicy. */
    memcpy(s.haslo, argv[1], dlugosc + 1);
    if (strcmp(s.haslo, "tajne") == 0) {
        s.zalogowany = 't';
    }
    printf(s.zalogowany == 't' ? "Poprawne haslo, witamy\n" : "Bledne haslo\n");
    return 0;
}
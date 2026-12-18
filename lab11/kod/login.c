/* login.c - celowo bledny program do laboratorium 11 (wariant C). Nie wzoruj sie na nim. */
#include <stdio.h>
#include <string.h>

struct sesja {
    char haslo[8];
    char zalogowany;
};

int main(int argc, char *argv[])
{
    struct sesja s;

    s.zalogowany = 'n';
    strcpy(s.haslo, argv[1]);
    if (strcmp(s.haslo, "tajne") == 0) {
        s.zalogowany = 't';
    }
    if (s.zalogowany == 't') {
        printf("Poprawne haslo, witamy\n");
    } else {
        printf("Bledne haslo\n");
    }
    return 0;
}

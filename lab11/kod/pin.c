/* pin.c - celowo bledny program do laboratorium 11 (wariant C). Nie wzoruj sie na nim. */
#include <stdio.h>

#define TAJNY_PIN 1234

int main(int argc, char *argv[])
{
    int pin;

    if (argc != 2) {
        printf("Uzycie: %s PIN\n", argv[0]);
        return 2;
    }
    if (argv[1][0] == '-') {
        printf("Atak zablokowany\n");
        return 1;
    }
    sscanf(argv[1], "%u", &pin);
    if (pin == TAJNY_PIN) {
        pin = -1;
    }
    if (pin == -1) {
        printf("PIN poprawny\n");
    } else {
        printf("PIN bledny\n");
    }
    return 0;
}

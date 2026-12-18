/* pin_poprawiony.c - naprawa programu pin.c (B, zadanie 2, krok 3).
 * Uzupelnij miejsca TODO. Reszta programu jest gotowa.
 *
 * 2.3a: jawne reguly wejscia (parsuj_pin przyjmuje wylacznie takie):
 *  - od 1 do 4 znakow,
 *  - wylacznie cyfry 0-9 (bez znaku + i -, bez spacji i innych bialych znakow, bez innych znakow),
 *  - wartosc w zakresie 0 do 9999.
 */
#include <errno.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define TAJNY_PIN 1234L

/* Zwraca true i zapisuje wartosc w *pin tylko dla wejscia zgodnego z regulami. */
static bool parsuj_pin(const char *tekst, long *pin)
{
    char *koniec;
    long wartosc;
    size_t dlugosc = strlen(tekst);

    /* 2.3b: reguly, ktorych strtol sam nie pilnuje - dlugosc 1-4 i wylacznie cyfry 0-9.
     * strspn liczy poczatkowe znaki ze zbioru cyfr; rowny dlugosci oznacza same cyfry. */
    if (dlugosc < 1 || dlugosc > 4)
        return false;
    if (strspn(tekst, "0123456789") != dlugosc)
        return false;

    /* 2.3c: przeliczenie strtol z kontrola errno, wskaznika konca i zakresu. */
    errno = 0;
    wartosc = strtol(tekst, &koniec, 10);
    if (errno == ERANGE)                   /* przekroczenie zakresu long */
        return false;
    if (*koniec != '\0')                   /* nie przeczytano calego wejscia */
        return false;
    if (wartosc < 0 || wartosc > 9999)     /* zakres z regul */
        return false;

    *pin = wartosc;
    return true;
}

int main(int argc, char *argv[])
{
    long pin;
    bool poprawny;

    if (argc != 2) {
        printf("Uzycie: %s PIN\n", argv[0]);
        return 2;
    }
    /* Bledny format to osobny wynik z osobnym kodem wyjscia: nie staje sie ani sukcesem, ani "PIN bledny". */
    if (!parsuj_pin(argv[1], &pin)) {
        printf("Niepoprawny format PIN\n");
        return 3;
    }
    /* Decyzja w osobnej zmiennej logicznej. W pin.c sukces oznaczala wartosc -1 w zmiennej z danymi. */
    poprawny = (pin == TAJNY_PIN);
    printf(poprawny ? "PIN poprawny\n" : "PIN bledny\n");
    return poprawny ? 0 : 1;
}
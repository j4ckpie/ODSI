# Laboratorium 11

## Polecenia kompilacji

```bash
# zwykly
gcc -O0 -o bin/login login_odrzucenie.c
# FORTIFY
gcc -O2 -D_FORTIFY_SOURCE=3 -o bin/login_fortify login_odrzucenie.c
# sanityzery (ASan + UBSan)
gcc -g -O1 -fsanitize=address,undefined -fno-omit-frame-pointer -o bin/login_asan login_odrzucenie.c
# ostrzezenia (dodawane do kompilacji)
#   -Wall -Wextra -Wconversion -Wformat=2 -Wformat-signedness
```

Poprawione pliki muszą kompilować się z ostrzeżeniami, `-Werror` i sanityzerami:

```bash
gcc -Wall -Wextra -Wconversion -Wformat=2 -Wformat-signedness -Werror \
    -g -O1 -fsanitize=address,undefined -fno-omit-frame-pointer -o bin/program plik.c
```

## Uruchomienie testów

Skrypt kompiluje w powyższych trybach i podaje wejścia z poleceń:

```bash
sh testy.sh 1        # login: przed naprawa i obie naprawy
sh testy.sh 2        # pin: ostrzezenie, przed naprawa i po naprawie
sh testy.sh 3        # raport: ASan i ostrzezenia, po naprawie
sh testy.sh koniec   # cztery poprawki z -Werror i sanityzerami
```

## Poprawione programy

- `login_odrzucenie.c`
- `login_ograniczenie.c`
- `pin_poprawiony.c`
- `raport_poprawiony.c`
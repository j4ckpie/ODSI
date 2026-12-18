#!/bin/sh
# testy.sh - kompiluje programy w trybach z polecen B i uruchamia podane tam wejscia.
# Uzycie w kontenerze, w katalogu /praca:  sh testy.sh 1 | 2 | 3 | koniec
# Dla kazdego wejscia wypisuje kod wyjscia i pierwszy wiersz wyjscia albo rodzaj bledu
# zgloszonego przez FORTIFY lub sanityzery. Wynikow nie interpretuje: to Twoja czesc zadania.
# Pliki wykonywalne trafiaja do bin/. Pelny komunikat zobaczysz, uruchamiajac program recznie,
# np. ./bin/raport_asan kwartalny

OSTRZEZENIA="-Wall -Wextra -Wconversion -Wformat=2 -Wformat-signedness"
SANITYZERY="-g -O1 -fsanitize=address,undefined -fno-omit-frame-pointer"
DLUGIE=AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA
BRAK=__brak_argumentu__
mkdir -p bin

# kompiluj PLIK_WYKONYWALNY ZRODLO OPCJE... ; wypisuje polecenie oraz ostrzezenia i bledy kompilatora.
kompiluj() {
    wynik=$1
    zrodlo=$2
    shift 2
    echo "\$ gcc $* -o bin/$wynik $zrodlo"
    if [ ! -f "$zrodlo" ]; then
        echo "  brak pliku $zrodlo"
        return 1
    fi
    gcc "$@" -o "bin/$wynik" "$zrodlo" 2>bin/kompilator.txt
    kod=$?
    grep -E 'warning:|error:' bin/kompilator.txt | sed 's/^/  /'
    [ $kod -eq 0 ] || echo "  BLAD KOMPILACJI (pelny komunikat: bin/kompilator.txt)"
    return $kod
}

# uruchom PLIK_WYKONYWALNY WEJSCIE... ; wejscie $BRAK oznacza uruchomienie bez argumentu.
uruchom() {
    program=$1
    shift
    for wejscie in "$@"; do
        if [ "$wejscie" = "$BRAK" ]; then
            wyjscie=$( { "./bin/$program"; } 2>&1 )
            kod=$?
            opis="(brak argumentu)"
        else
            wyjscie=$( { "./bin/$program" "$wejscie"; } 2>&1 )
            kod=$?
            opis="\"$wejscie\""
        fi
        linia=$(printf '%s\n' "$wyjscie" | grep -m1 -oE 'AddressSanitizer: [a-z-]+|buffer overflow detected|runtime error: .*')
        # Bez zgloszenia narzedzia: wszystkie wiersze wyjscia, oddzielone znakiem |.
        [ -n "$linia" ] || linia=$(printf '%s\n' "$wyjscie" | paste -sd '|' - | sed 's/|/ | /g')
        printf '  %-36s kod %-4s %s\n' "$opis" "$kod" "$(printf '%s' "$linia" | cut -c1-72)"
    done
}

zadanie1() {
    echo "== Zadanie 1: login.c przed naprawa"
    for tryb in zwykly fortify asan; do
        case $tryb in
            zwykly) kompiluj login login.c -O0 ;;
            fortify) kompiluj login_fortify login.c -O2 -D_FORTIFY_SOURCE=3 ;;
            asan) kompiluj login_asan login.c $SANITYZERY ;;
        esac
        program=login
        [ $tryb = zwykly ] || program=login_$tryb
        uruchom $program $BRAK tajne abcdefg abcdefgh abcdefght $DLUGIE
    done
    echo "== Zadanie 1: naprawy z ostrzezeniami i sanityzerami"
    for p in login_odrzucenie login_ograniczenie; do
        kompiluj ${p}_asan $p.c $OSTRZEZENIA $SANITYZERY \
            && uruchom ${p}_asan $BRAK tajne abcdefg abcdefgh abcdefght tajneXYZ $DLUGIE
    done
}

zadanie2() {
    echo "== Zadanie 2: pin.c z ostrzezeniami"
    kompiluj pin pin.c -O0 $OSTRZEZENIA
    echo "\$ to samo bez -Wformat-signedness:"
    tekst=$(gcc -Wall -Wextra -Wconversion -Wformat=2 -c pin.c -o /dev/null 2>&1 | grep 'warning:')
    printf '  %s\n' "${tekst:-(brak ostrzezen)}"
    echo "== Zadanie 2: pin.c przed naprawa"
    uruchom pin 1234 1235 4294967295 " -1" 1234abc abc 99999999999999999999
    echo "== Zadanie 2: naprawa z ostrzezeniami i sanityzerami"
    kompiluj pin_poprawiony_asan pin_poprawiony.c $OSTRZEZENIA $SANITYZERY \
        && uruchom pin_poprawiony_asan 1234 1235 4294967295 " -1" 1234abc abc 99999999999999999999 "" " 1234"
}

zadanie3() {
    echo "== Zadanie 3: raport.c przed naprawa"
    kompiluj raport raport.c -O0 && uruchom raport kwartalny
    kompiluj raport_asan raport.c $SANITYZERY && uruchom raport_asan kwartalny
    echo "  pelny raport z wierszami bledu i przydzialu: ./bin/raport_asan kwartalny"
    echo "\$ ostrzezenia raport.c:"
    gcc $OSTRZEZENIA -O0 -c raport.c -o /dev/null 2>&1 | grep 'warning:' | sed 's/^/  /'
    echo "== Zadanie 3: raport_poprawiony.c z ostrzezeniami i sanityzerami"
    kompiluj raport_poprawiony_asan raport_poprawiony.c $OSTRZEZENIA $SANITYZERY \
        && uruchom raport_poprawiony_asan $BRAK kwartalny "" $DLUGIE
}

koniec() {
    echo "== Testy koncowe: cztery poprawione programy z -Werror i sanityzerami"
    bledy=0
    for p in login_odrzucenie login_ograniczenie pin_poprawiony raport_poprawiony; do
        kompiluj ${p}_koniec $p.c $OSTRZEZENIA -Werror $SANITYZERY || bledy=$((bledy + 1))
    done
    [ -x bin/login_odrzucenie_koniec ] && uruchom login_odrzucenie_koniec $BRAK tajne abcdefg abcdefgh abcdefght tajneXYZ $DLUGIE
    [ -x bin/login_ograniczenie_koniec ] && uruchom login_ograniczenie_koniec $BRAK tajne abcdefg abcdefgh abcdefght tajneXYZ $DLUGIE
    [ -x bin/pin_poprawiony_koniec ] && uruchom pin_poprawiony_koniec $BRAK 1234 1235 4294967295 " -1" 1234abc abc 99999999999999999999 "" " 1234"
    [ -x bin/raport_poprawiony_koniec ] && uruchom raport_poprawiony_koniec $BRAK kwartalny "" $DLUGIE
    echo "programy, ktore sie nie skompilowaly: $bledy"
}

rm -f bin/*_koniec
case $1 in
    1) zadanie1 ;;
    2) zadanie2 ;;
    3) zadanie3 ;;
    koniec) koniec ;;
    *) echo "Uzycie: sh testy.sh 1 | 2 | 3 | koniec"; exit 2 ;;
esac

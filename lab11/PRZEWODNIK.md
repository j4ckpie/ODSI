# Przewodnik do laboratorium 11: C

## Co masz umieć po zajęciach

Wskazać przyczynę błędu pamięci lub parsowania, odczytać raport narzędzia i sprawdzić poprawkę wejściami poprawnymi, granicznymi i błędnymi.

## Kontrola na początku zajęć

Wykonaj START.md. Umiej skompilować i uruchomić program w kontenerze, odczytać `echo $?` i podać pusty argument `""` oraz argument ze spacją `" -1"`. Przeczytaj trzy programy i szkielety poprawek z miejscami `TODO`, a potem uruchom `sh testy.sh 1`. Przećwicz różnicę `sizeof` tablicy i `strlen` napisu.

## Wskazówki

- NUL jest bajtem o wartości 0, nie cyfrą `'0'`. Tablica 8 bajtów mieści 7 jednobajtowych znaków i NUL; znaki UTF-8 mogą zajmować kilka bajtów.
- Przed `argv[1]` sprawdź `argc`. Przed kopiowaniem sprawdź rozmiar źródła i pojemność celu. `strncpy` nie gwarantuje NUL, jeśli źródło jest za długie.
- Zapis poza tablicę pozostaje błędem także wtedy, gdy trafia do następnego pola tej samej struktury. Niezdefiniowane zachowanie nie ma jednego poprawnego wyniku. Zapisz obserwację, opcje kompilatora i przyczynę błędu.
- `strtol`: wyzeruj `errno`, użyj podstawy 10 i wskaźnika końca. Sprawdź, czy odczytano choć jedną cyfrę, czy odczytano całe wejście, czy nie wystąpiło ERANGE i czy liczba mieści się w zakresie zadania. Białe znaki i znak liczby trzeba kontrolować osobno, jeśli reguły ich zabraniają.
- ASan: zacznij od pierwszego błędu i pierwszej ramki stosu należącej do Twojego kodu. Znajdź operację i przydział/zwolnienie. Po poprawce uruchom ponownie: pierwszy błąd może zasłaniać następny.
- W szkieletach komentarz przy `TODO` mówi, co sprawdzić, ale nie podaje gotowego kodu. Gotowe fragmenty, np. kontrolę liczby argumentów, też musisz umieć wyjaśnić.
- Rozmiary i długości mają typ `size_t`; format w printf to `%zu`. Rzutowanie do int nie naprawia ryzyka utraty zakresu.

## Punkty kontrolne

- Dwie poprawki loginu nie czytają brakującego argumentu i nie uznają obciętego, za długiego hasła za właściwe.
- PIN ma jawną gramatykę i osobną decyzję logiczną; błędny format nie staje się sukcesem.
- Raport ma miejsce na NUL, zwalnia pamięć po ostatnim użyciu i przechodzi testy z ostrzeżeniami oraz sanityzerami. Sprawdź także brak argumentu, pusty tytuł i dłuższy tytuł. Dla tekstu „Raport: kwartalny” długość to 17 B, pojemność z NUL to 18 B.

## Krótki raport i dowody

Na bieżąco zapisuj: wejście, oczekiwany wynik, wynik przed, wynik po i jednozdaniowy wniosek. Na pierwszej stronie podaj dane autora, repozytorium i commit, następnie trzy zwięzłe sekcje zadań. Pełne logi, ładunki i polecenia mogą być w `dowody.md` w repozytorium. Nie kopiuj tokenów ani kluczy prywatnych. Oddajesz jeden plik PDF z raportem do piątku 18 grudnia; części dodatkowe nie wpływają na pełną punktację.

Nie czekaj do końca z diagnozą problemu. Po 5 minutach bez postępu wróć do punktu kontrolnego i pokaż prowadzącemu ostatni działający krok, wejście oraz komunikat błędu.

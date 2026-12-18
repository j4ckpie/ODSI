# Środowisko laboratorium 11 (wariant C)

Instrukcja na początek zajęć. Prowadzący wcześniej przygotowuje obrazy i narzędzia na stanowiskach; poniższe kroki budowania i pobierania służą także temu przygotowaniu. Wymagane: Docker z kontenerami Linux i Docker Compose. W Windows używaj Docker Desktop z WSL 2. Na Linuksie możesz zamiast kontenera użyć własnego GCC 12 lub nowszego z `libasan` i `libubsan`. Wszystkie komendy wykonuj w katalogu zawierającym `compose.yaml`.

```text
docker version
docker compose version
docker compose build c
docker compose run --rm c gcc --version
docker compose run --rm c sh -c "printf 'int main(void){int t[2]; return t[2];}' > test.c && gcc -g -fsanitize=address test.c -o test && ./test; rm -f test test.c"
```

Oczekiwane: `gcc (Debian 14...)` oraz raport `AddressSanitizer: stack-buffer-overflow`. Ten raport jest poprawnym wynikiem testu: pokazuje, że sanityzer działa. Przy pierwszej budowie potrzebny jest internet. Obraz bazuje na `debian:trixie-slim` z GCC i ma około 280 MB.

## Praca na zajęciach

Otwórz powłokę w kontenerze: `docker compose run --rm c bash`. Katalog roboczy `/praca` to `kod/` na Twoim komputerze, więc pliki edytujesz w swoim edytorze, a kompilujesz i uruchamiasz w kontenerze. Wyjście z powłoki: `exit`.

## Pliki

| Plik w `kod/` | Program |
|---|---|
| `login.c` | Sprawdzanie hasła, bufor w strukturze |
| `pin.c` | Sprawdzanie czterocyfrowego PIN-u |
| `raport.c` | Budowa napisu na stercie |
| `login_odrzucenie.c`, `login_ograniczenie.c` | Szkielety dwóch napraw `login.c` (TODO 1.3a i 1.3b) |
| `pin_poprawiony.c` | Szkielet naprawy `pin.c` (TODO 2.3a-2.3c) |
| `raport_poprawiony.c` | Kopia `raport.c` do naprawy, bez oznaczeń |
| `testy.sh` | Kompilacja w trybach z B i wejścia z zadań: `sh testy.sh 1`, `2`, `3`, `koniec` |

Programy `login.c`, `pin.c` i `raport.c` są celowo błędne i służą wyłącznie do ćwiczeń na Twoim komputerze. Poprawki wprowadzasz w szkieletach. `.gitignore` pomija pliki wykonywalne i katalog `bin/`.

## Rozwiązywanie problemów

- Zmienna `ASAN_OPTIONS=detect_leaks=0` w kontenerze wyłącza wykrywanie wycieków, które w części konfiguracji Dockera kończy się błędem narzędzia. Nie wpływa na zadania.
- Wejście ze spacją na początku podawaj w cudzysłowie, np. `./pin " -1"`.
- Pliki z Windows zapisuj z końcami wierszy LF; `.gitattributes` pilnuje tego w repozytorium.
- Kod wyjścia sprawdzisz poleceniem `echo $?` zaraz po uruchomieniu programu.

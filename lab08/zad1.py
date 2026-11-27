import sys, time

def potega_mod(podstawa, wykladnik, n):
    wynik = 1
    podstawa = podstawa % n
    while wykladnik > 0:
        if wykladnik & 1:
            wynik = (wynik * podstawa) % n
        podstawa = (podstawa * podstawa) % n
        wykladnik >>= 1
    return wynik

def faktoryzuj(n):
    if n % 2 == 0:
        return 2, n // 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return d, n // d
        d += 2
    return n, 1

# testy poprawnosci potegowania z polecenia
assert potega_mod(4, 13, 497) == 445, "test 4^13 mod 497"
assert potega_mod(123456, 0, 1466056398307) == 1, "test a^0 = 1"
print("Test potegowania: 4^13 mod 497 =", potega_mod(4, 13, 497), "(oczekiwane 445)")
print("Test potegowania: a^0 mod n =", potega_mod(123456, 0, 1466056398307), "(oczekiwane 1)")
print()

sciezka = sys.argv[1] if len(sys.argv) > 1 else "male_rsa.txt"
tresc = open(sciezka).read()

# parsowanie n, e, c (lista liczb po przecinku)
dane = {}
for linia in tresc.splitlines():
    if "=" in linia:
        klucz, wartosc = linia.split("=", 1)
        dane[klucz.strip()] = wartosc.strip()
n = int(dane["n"])
e = int(dane["e"])
bloki = [int(x) for x in dane["c"].split(",")]
print(f"n = {n}  ({n.bit_length()} bitow)")
print(f"e = {e}")
print(f"liczba blokow szyfrogramu: {len(bloki)}")
print()

# faktoryzacja n z pomiarem czasu
start = time.perf_counter()
p, q = faktoryzuj(n)
czas = time.perf_counter() - start
assert p * q == n, "p*q != n"
print(f"p = {p}")
print(f"q = {q}")
print(f"sprawdzenie p*q = n: {p * q == n}")
print(f"czas faktoryzacji: {czas:.6f} s")
print()

# phi oraz klucz prywatny
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)
print(f"phi(n) = {phi}")
print(f"d = {d}")
print(f"sprawdzenie (e*d) mod phi = {(e * d) % phi}  (oczekiwane 1)")
print()

# odszyfrowanie
bajty = bytearray()
for c in bloki:
    m = potega_mod(c, d, n)
    bajty += m.to_bytes(4, "big")
tekst = bajty.decode("utf-8")
print("Odszyfrowany tekst jawny:")
print(tekst)
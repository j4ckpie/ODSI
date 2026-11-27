import os
from cryptography.hazmat.primitives import serialization, hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

LOGIN_GITHUB = "j4ckpie"
HASLO = b"Lab8-cwiczenie"
OAEP = padding.OAEP(mgf=padding.MGF1(hashes.SHA256()), algorithm=hashes.SHA256(), label=None)

def odszyfruj_paczke(dane, priv):
    modul = priv.key_size // 8
    if len(dane) < 2:
        raise ValueError("plik krotszy niz 2 B naglowka")
    L = int.from_bytes(dane[:2], "big")
    if L != modul:
        raise ValueError(f"L={L} rozne od dlugosci modulu RSA {modul} B")
    if len(dane) < 2 + L + 12 + 16:
        raise ValueError("plik uciety: brak nonce lub tagu")
    enc_key = dane[2:2+L]
    nonce = dane[2+L:2+L+12]
    ct = dane[2+L+12:]
    aes_key = priv.decrypt(enc_key, OAEP)
    return AESGCM(aes_key).decrypt(nonce, ct, None)

def zbuduj_paczke(pub, tekst):
    aes_key = AESGCM.generate_key(bit_length=256)
    nonce = os.urandom(12)
    ct = AESGCM(aes_key).encrypt(nonce, tekst.encode("utf-8"), None)
    enc_key = pub.encrypt(aes_key, OAEP)
    L = len(enc_key).to_bytes(2, "big")
    return L + enc_key + nonce + ct

# 1.
priv = serialization.load_pem_private_key(open("klucz_prywatny.pem", "rb").read(), password=HASLO)
dane = open("paczka.bin", "rb").read()
L_paczka = int.from_bytes(dane[:2], "big")
tekst = odszyfruj_paczke(dane, priv).decode("utf-8")
pierwszy_wiersz = tekst.splitlines()[0]
print(f"paczka.bin: L = {L_paczka} B, dlugosc pliku {len(dane)} B")
print(f"Pierwszy wiersz odszyfrowanego tekstu: {pierwszy_wiersz}")

slowo = None
for linia in tekst.splitlines():
    if "kontrolne" in linia.lower() and ":" in linia:
        slowo = linia.split(":", 1)[1].strip()
print(f"Slowo kontrolne odczytane z paczki: {'(znalezione)' if slowo else '(BRAK)'}")

# 2.
pub_prow = serialization.load_pem_public_key(open("klucz_prowadzacego.pem", "rb").read())
odpowiedz_tekst = f"{slowo}\n{LOGIN_GITHUB}"
odp = zbuduj_paczke(pub_prow, odpowiedz_tekst)
open("odpowiedz.bin", "wb").write(odp)
L_odp = int.from_bytes(odp[:2], "big")
print(f"\nodpowiedz.bin: L = {L_odp} B, dlugosc pliku {len(odp)} B (login w wierszu 2: {LOGIN_GITHUB!r})")

# 3.
kopia = bytearray(dane)
kopia[-1] ^= 1
try:
    odszyfruj_paczke(bytes(kopia), priv)
    print("\nKopia ze zmienionym bajtem: ODSZYFROWANA (nie powinno sie zdarzyc)")
except (InvalidTag, ValueError) as e:
    print(f"\nKopia ze zmienionym bajtem: ODRZUCONA ({type(e).__name__})")
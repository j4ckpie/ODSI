import sys, hashlib
from multiprocessing import Pool
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

KLUCZ = bytes.fromhex("603deb1015ca71be2b73aef0857d77811f352c073b6108d72d9810a30914dff4")
IV = bytes.fromhex("000102030405060708090a0b0c0d0e0f")
PORCJA = 64 * 1024

def odszyfruj_cbc(args):
    iv, porcja = args
    d = Cipher(algorithms.AES(KLUCZ), modes.CBC(iv)).decryptor()
    return d.update(porcja) + d.finalize()

def usun_pkcs7(dane):
    n = dane[-1]
    return dane[:-n]

if __name__ == "__main__":
    sciezka = sys.argv[1] if len(sys.argv) > 1 else "cbc.bin"
    ct = open(sciezka, "rb").read()

    porcje = []
    for o in range(0, len(ct), PORCJA):
        iv = IV if o == 0 else ct[o-16:o]
        porcje.append((iv, ct[o:o+PORCJA]))

    with Pool(4) as pula:
        czesci = pula.map(odszyfruj_cbc, porcje)
    polaczone = b"".join(czesci)
    tekst = usun_pkcs7(polaczone)

    d = Cipher(algorithms.AES(KLUCZ), modes.CBC(IV)).decryptor()
    seq = d.update(ct) + d.finalize()
    seq_tekst = usun_pkcs7(seq)

    print(f"porcja: {PORCJA} B, porcji: {len(porcje)}")
    print(f"rownolegly == sekwencyjny: {tekst == seq_tekst}")
    print(f"dlugosc tekstu: {len(tekst)} B")
    print(f"SHA-256 tekstu: {hashlib.sha256(tekst).hexdigest()}")
    print(f"ostatni wiersz: {tekst.decode('utf-8').splitlines()[-1]}")
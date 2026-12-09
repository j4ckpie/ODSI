import sys, hashlib
from multiprocessing import Pool
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

KLUCZ = bytes.fromhex("603deb1015ca71be2b73aef0857d77811f352c073b6108d72d9810a30914dff4")
PORCJA = 64 * 1024

def szyfruj_ecb(porcja):
    e = Cipher(algorithms.AES(KLUCZ), modes.ECB()).encryptor()
    return e.update(porcja) + e.finalize()

if __name__ == "__main__":
    sciezka = sys.argv[1] if len(sys.argv) > 1 else "dane.bin"
    dane = open(sciezka, "rb").read()
    porcje = [dane[i:i+PORCJA] for i in range(0, len(dane), PORCJA)]

    with Pool(4) as pula:
        czesci = pula.map(szyfruj_ecb, porcje)
    rownolegly = b"".join(czesci)

    e = Cipher(algorithms.AES(KLUCZ), modes.ECB()).encryptor()
    sekwencyjny = e.update(dane) + e.finalize()

    print(f"porcja: {PORCJA} B ({PORCJA//16} blokow), porcji: {len(porcje)}")
    print(f"rownolegly == sekwencyjny: {rownolegly == sekwencyjny}")
    print(f"SHA-256 kryptogramu: {hashlib.sha256(rownolegly).hexdigest()}")

    bloki = [rownolegly[i:i+16] for i in range(0, len(rownolegly), 16)]
    print(f"blokow 16 B: {len(bloki)}, roznych: {len(set(bloki))}")
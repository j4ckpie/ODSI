import sys, os, time, hashlib, statistics
from multiprocessing import Pool
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

KLUCZ = bytes.fromhex("603deb1015ca71be2b73aef0857d77811f352c073b6108d72d9810a30914dff4")
NONCE = bytes.fromhex("f0f1f2f3f4f5f6f7")
PORCJA = 64 * 1024

def szyfruj_ctr(args):
    offset, porcja = args
    iv = NONCE + (offset // 16).to_bytes(8, "big")
    e = Cipher(algorithms.AES(KLUCZ), modes.CTR(iv)).encryptor()
    return e.update(porcja) + e.finalize()

def zadania(dane):
    return [(o, dane[o:o+PORCJA]) for o in range(0, len(dane), PORCJA)]

def przetworz_sekwencyjnie(dane):
    return b"".join(szyfruj_ctr(z) for z in zadania(dane))

def przetworz_pula(pula, dane):
    return b"".join(pula.map(szyfruj_ctr, zadania(dane)))

if __name__ == "__main__":
    sciezka = sys.argv[1] if len(sys.argv) > 1 else "dane.bin"
    dane = open(sciezka, "rb").read()
    with Pool(4) as pula:
        rownolegly = przetworz_pula(pula, dane)
    sekwencyjny = przetworz_sekwencyjnie(dane)
    bloki = [rownolegly[i:i+16] for i in range(0, len(rownolegly), 16)]
    print(f"rownolegly == sekwencyjny: {rownolegly == sekwencyjny}")
    print(f"SHA-256 kryptogramu: {hashlib.sha256(rownolegly).hexdigest()}")
    print(f"blokow 16 B: {len(bloki)}, roznych: {len(set(bloki))}")

    POWT = 3
    MIB = 8
    bufor = os.urandom(MIB * 1024 * 1024)
    print(f"\nPomiar 8 MiB (porcja {PORCJA} B), {POWT} powtorzenia, mediana")

    with Pool(4) as pula:
        assert przetworz_pula(pula, bufor) == przetworz_sekwencyjnie(bufor)

    def mediana(xs):
        return statistics.median(xs)

    przetworz_sekwencyjnie(bufor)
    seq = [ ]
    for _ in range(POWT):
        t = time.perf_counter(); przetworz_sekwencyjnie(bufor); seq.append(time.perf_counter() - t)
    seq_med = mediana(seq)

    def pomiar_puli(n):
        przetw, calosc = [], []
        for _ in range(POWT):
            t0 = time.perf_counter()
            with Pool(n) as pula:
                przetworz_pula(pula, bufor)
                tp = time.perf_counter()
                przetworz_pula(pula, bufor)
                przetw.append(time.perf_counter() - tp)
            calosc.append(time.perf_counter() - t0)
        return mediana(przetw), mediana(calosc)

    p1_przetw, p1_calosc = pomiar_puli(1)
    p4_przetw, p4_calosc = pomiar_puli(4)

    def mbps(czas):
        return MIB / czas

    print(f"{'wariant':<14}{'przetwarzanie':>16}{'przepustowosc':>16}{'calosc puli':>16}")
    print(f"{'sekwencyjnie':<14}{seq_med:>14.4f} s{mbps(seq_med):>13.1f} MiB/s{'-':>16}")
    print(f"{'pula 1':<14}{p1_przetw:>14.4f} s{mbps(p1_przetw):>13.1f} MiB/s{p1_calosc:>14.4f} s")
    print(f"{'pula 4':<14}{p4_przetw:>14.4f} s{mbps(p4_przetw):>13.1f} MiB/s{p4_calosc:>14.4f} s")
    print(f"\nrdzenie CPU: {os.cpu_count()}, jezyk: Python {sys.version.split()[0]}, pula: multiprocessing.Pool (procesy)")
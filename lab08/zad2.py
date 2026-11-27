from cryptography.hazmat.primitives.asymmetric import rsa, padding
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.exceptions import InvalidSignature

LOGIN_GITHUB = "j4ckpie"
PSS = padding.PSS(mgf=padding.MGF1(hashes.SHA256()), salt_length=32)

def weryfikuj(pub, dane, podpis):
    try:
        pub.verify(podpis, dane, PSS, hashes.SHA256())
        return True
    except InvalidSignature:
        return False

# 1.
pub_podpisu = serialization.load_pem_public_key(open("klucz_podpisu.pem", "rb").read())
print(f"Klucz podpisujacego: RSA {pub_podpisu.key_size} bitow\n")

dokumenty = ["faktura.txt", "protokol.txt", "regulamin.txt", "umowa.txt"]
print("Weryfikacja dokumentow kluczem klucz_podpisu.pem:")
for nazwa in dokumenty:
    dane = open(f"dokumenty/{nazwa}", "rb").read()
    podpis = open(f"dokumenty/{nazwa}.sig", "rb").read()
    status = "OK" if weryfikuj(pub_podpisu, dane, podpis) else "BLAD"
    print(f"  {nazwa:16} -> {status}")
print()

# 2.
klucz = rsa.generate_private_key(public_exponent=65537, key_size=3072)
tresc = f"Laboratorium 8: {LOGIN_GITHUB}"
open("podpis.txt", "w").write(tresc)
dane = open("podpis.txt", "rb").read()
podpis = klucz.sign(dane, PSS, hashes.SHA256())
open("podpis.txt.sig", "wb").write(podpis)
pem_pub = klucz.public_key().public_bytes(
    encoding=serialization.Encoding.PEM,
    format=serialization.PublicFormat.SubjectPublicKeyInfo,
)
open("moj_klucz_publiczny.pem", "wb").write(pem_pub)
print(f"Wygenerowano wlasna pare RSA 3072, tresc podpis.txt: {tresc!r}")
print(f"Podpis wlasny (podpis.txt): {len(podpis)} B")

pub_moj = serialization.load_pem_public_key(pem_pub)
przed = weryfikuj(pub_moj, dane, podpis)
print(f"Weryfikacja wlasnego podpisu PRZED zmiana: {'OK' if przed else 'BLAD'}")

# 3.
kopia = bytearray(dane)
kopia[0] ^= 1
po = weryfikuj(pub_moj, bytes(kopia), podpis)

print(f"Weryfikacja wlasnego podpisu PO zmianie bajtu: {'OK' if po else 'BLAD'}")
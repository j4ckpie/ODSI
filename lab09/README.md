# Laboratorium 9

## Uruchomienie

W katalogu z `compose.yaml`:

```bash
docker compose build web
docker compose up -d web
docker compose exec web httpd -t          # Syntax OK
# po zmianie konfiguracji tls.conf:
docker compose restart web
```

Narzędzie `openssl` pracuje w katalogu `/pki`:
`docker compose run --rm narzedzia <argumenty>`. Hasło do `ca.key` program pyta interaktywnie (nie zapisujemy go w repozytorium).

## Polecenia OpenSSL (bez haseł)

### CA (zadanie 1)

```bash
docker compose run --rm narzedzia genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -aes-256-cbc -out ca.key
docker compose run --rm narzedzia req -new -x509 -key ca.key -days 30 -subj "/CN=Lab9 CA j4ckpie" -addext "basicConstraints=critical,CA:TRUE" -addext "keyUsage=critical,keyCertSign,cRLSign" -out ca.crt
```

### Certyfikat serwera (zadanie 1)

```bash
docker compose run --rm narzedzia genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out serwer.key
docker compose run --rm narzedzia req -new -key serwer.key -subj "/CN=localhost" -out serwer.csr
docker compose run --rm narzedzia x509 -req -in serwer.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 30 -sha256 -extfile serwer.ext -out serwer.crt
docker compose run --rm narzedzia verify -CAfile ca.crt -purpose sslserver serwer.crt
```

### Certyfikat klienta (zadanie 3)

```bash
docker compose run --rm narzedzia genpkey -algorithm EC -pkeyopt ec_paramgen_curve:P-256 -out klient.key
docker compose run --rm narzedzia req -new -key klient.key -subj "/CN=student-j4ckpie" -out klient.csr
docker compose run --rm narzedzia x509 -req -in klient.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 30 -sha256 -extfile klient.ext -out klient.crt
docker compose run --rm narzedzia verify -CAfile ca.crt -purpose sslclient klient.crt
```

## Pliki rozszerzeń

`pki/serwer.ext`:
```
subjectAltName = DNS:localhost
extendedKeyUsage = serverAuth
keyUsage = critical, digitalSignature
basicConstraints = critical, CA:FALSE
```

`pki/klient.ext`:
```
extendedKeyUsage = clientAuth
keyUsage = critical, digitalSignature
basicConstraints = critical, CA:FALSE
```

## Konfiguracja

`konfiguracja/tls.conf` zawiera dwa VirtualHost:
- port 8443 (zadanie 2): TLS 1.2/1.3, certyfikat i klucz serwera z `/pki`.
- port 9443 (zadanie 3): mTLS z `SSLVerifyClient require`, `SSLVerifyDepth 1` i `SSLCACertificateFile /pki/ca.crt`, DocumentRoot `htdocs-mtls`.

## Testy

```bash
# zadanie 2 (8443)
docker compose exec web curl -sS -o /dev/null -w "%{http_code}\n" --cacert /pki/ca.crt https://localhost:8443/
docker compose exec web sh -c "openssl s_client -connect localhost:8443 -CAfile /pki/ca.crt -verify_hostname localhost -verify_return_error -brief </dev/null"

# zadanie 3 (9443)
docker compose exec web curl -sS -o /dev/null -w "%{http_code}\n" --cacert /pki/ca.crt --cert /pki/klient.crt --key /pki/klient.key https://localhost:9443/
```
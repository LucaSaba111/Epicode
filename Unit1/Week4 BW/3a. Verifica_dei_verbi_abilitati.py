"""Verifica dei metodi (verbi) HTTP abilitati su un URL.

Build Week 1 (Theta): per ogni metodo della lista invia una richiesta e
classifica la risposta; poi legge l'header 'Allow' restituito da OPTIONS.

Attenzione: PUT, DELETE, POST e PATCH possono modificare dati sul server.
Usare solo su sistemi di laboratorio o con autorizzazione esplicita.
Con --safe vengono testati solo i metodi che non modificano lo stato
(GET, HEAD, OPTIONS).

Uso:
    python "3a. Verifica_dei_verbi_abilitati.py" [URL] [--safe] [--timeout 5]
    (senza URL lo script lo chiede in modo interattivo)
"""
import argparse
from urllib.parse import urlparse

import requests

ALL_METHODS = ['GET', 'POST', 'PUT', 'DELETE', 'OPTIONS', 'PATCH', 'HEAD']
SAFE_METHODS = ['GET', 'HEAD', 'OPTIONS']
# 405 = Method Not Allowed, 501 = Not Implemented: in entrambi i casi il metodo non e' abilitato
NOT_ALLOWED = {405, 501}


def valid_url(url):
    parsed = urlparse(url)
    return parsed.scheme in ('http', 'https') and bool(parsed.netloc)


def check_all_http_methods(url, methods, timeout):
    print("\n--- Verifica di tutti i metodi HTTP abilitati e non abilitati ---")
    results = {}

    for method in methods:
        try:
            # Invia una richiesta con il metodo specifico (senza seguire i redirect)
            response = requests.request(method, url, timeout=timeout, allow_redirects=False)

            if response.status_code in NOT_ALLOWED:
                results[method] = f"Non abilitato ({response.status_code} {response.reason})"
            else:
                results[method] = f"Abilitato (Status Code: {response.status_code})"
        except requests.exceptions.RequestException as e:
            results[method] = f"Errore durante la richiesta: {e}"

    # Stampa i risultati
    print("\n--- Risultati ---")
    for method, status in results.items():
        print(f"{method}: {status}")

    # Dettagli aggiuntivi: prova a ottenere metodi supportati tramite OPTIONS
    try:
        print("\n--- Tentativo con OPTIONS per recuperare i metodi supportati ---")
        response_options = requests.options(url, timeout=timeout, allow_redirects=False)
        if "Allow" in response_options.headers:
            allowed_methods = response_options.headers["Allow"]
            print("Metodi dichiarati dal server nell'header 'Allow':")
            for method in allowed_methods.split(","):
                print(f"- {method.strip()}")
        else:
            print("Il server non ha restituito l'header 'Allow'.")
    except requests.exceptions.RequestException as e:
        print(f"Errore durante la richiesta OPTIONS: {e}")


def main():
    parser = argparse.ArgumentParser(description="Verifica i metodi HTTP abilitati su un URL.")
    parser.add_argument("url", nargs="?", help="URL da verificare (es. http://192.168.1.10)")
    parser.add_argument("--safe", action="store_true",
                        help="testa solo GET, HEAD e OPTIONS (nessun metodo che modifica dati)")
    parser.add_argument("--timeout", type=float, default=5.0,
                        help="timeout in secondi per ogni richiesta (default 5)")
    args = parser.parse_args()
    methods = SAFE_METHODS if args.safe else ALL_METHODS

    url = args.url
    while True:
        if not url:
            url = input("Inserisci l'URL (es. https://example.com): ").strip()
        if valid_url(url):
            check_all_http_methods(url, methods, args.timeout)
        else:
            print("URL non valido: deve iniziare con http:// o https://")
        if args.url:
            break
        another = input("\nVuoi verificare un altro URL? (s/n): ").strip().lower()
        if another != 's':
            print("Programma terminato.")
            break
        url = None


if __name__ == "__main__":
    main()

"""HTTP Request Tester: invia richieste GET, POST, PUT o DELETE a un URL.

Build Week 1 (Theta): mostra status code, header e body della risposta.
Per POST e PUT il corpo va inserito in formato JSON.

Usare solo su sistemi di laboratorio o con autorizzazione esplicita:
POST, PUT e DELETE possono modificare dati sul server.

Uso:
    python "3a. verbi_http_https_rev.py" [--timeout 10]
"""
import argparse
import json
from urllib.parse import urlparse

import requests

# Mappiamo le scelte del menu alle richieste HTTP corrispondenti
HTTP_METHODS = {
    '1': ('GET', requests.get),
    '2': ('POST', requests.post),
    '3': ('PUT', requests.put),
    '4': ('DELETE', requests.delete),
}


def send_request(timeout):
    print("\n--- HTTP Request Tester ---")
    for key, (name, _) in HTTP_METHODS.items():
        print(f"{key}. {name}")

    choice = input("Seleziona il tipo di richiesta (1-4): ").strip()

    if choice not in HTTP_METHODS:
        print("Scelta non valida. Riprova.")
        return

    url = input("Inserisci l'URL: ").strip()
    parsed = urlparse(url)
    if parsed.scheme not in ('http', 'https') or not parsed.netloc:
        print("Errore: L'URL non è valido. Assicurati di includere 'http://' o 'https://'.")
        return

    data = None
    if choice in ['2', '3']:  # POST e PUT richiedono i dati
        raw_data = input("Inserisci i dati (in formato JSON, es. {\"chiave\": \"valore\"}): ")
        try:
            data = json.loads(raw_data)  # Conversione sicura da JSON
        except json.JSONDecodeError:
            print("Formato dati non valido. Devono essere in formato JSON valido.")
            return

    try:
        _, method = HTTP_METHODS[choice]
        if data is not None:  # Invia dati solo per POST e PUT (anche se il JSON e' vuoto, es. {})
            response = method(url, json=data, timeout=timeout)
        else:
            response = method(url, timeout=timeout)

        print("\n--- Risposta dal server ---")
        print(f"Status Code: {response.status_code}")
        print("Headers:")
        for key, value in response.headers.items():
            print(f"  {key}: {value}")
        print("\nBody:")
        print(response.text)

    except requests.exceptions.Timeout:
        print(f"Errore: nessuna risposta entro {timeout} secondi.")
    except requests.exceptions.ConnectionError:
        print("Errore: Non è stato possibile connettersi al server. Controlla l'URL.")
    except requests.exceptions.RequestException as e:
        print(f"Errore durante la richiesta: {e}")


def main():
    parser = argparse.ArgumentParser(description="Invia richieste HTTP GET/POST/PUT/DELETE a un URL.")
    parser.add_argument("--timeout", type=float, default=10.0,
                        help="timeout in secondi per ogni richiesta (default 10)")
    args = parser.parse_args()

    while True:
        send_request(args.timeout)
        another = input("\nVuoi inviare un'altra richiesta? (s/n): ").strip().lower()
        if another != 's':
            print("Programma terminato.")
            break


if __name__ == "__main__":
    main()

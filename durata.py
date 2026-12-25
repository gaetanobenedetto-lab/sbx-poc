"""Converte durate come "1h30m" in secondi."""

import re
import sys

UNITA = {"h": 3600, "m": 60, "s": 1}


def in_secondi(testo):
    """Restituisce i secondi totali; solleva ValueError se il testo non è valido."""
    parti = re.findall(r"(\d+)([hms])", testo)
    if not parti or "".join(numero + unita for numero, unita in parti) != testo:
        raise ValueError(f"durata non valida: {testo!r}")
    return sum(int(numero) * UNITA[unita] for numero, unita in parti)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("uso: python3 durata.py 1h30m")
    try:
        print(in_secondi(sys.argv[1]))
    except ValueError as errore:
        sys.exit(str(errore))

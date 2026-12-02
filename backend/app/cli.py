"""Polecenia autora projektu (z katalogu backend):

    python -m app.cli sync LEA [KOD ...]   pobiera pliki wydań z MTGJSON do backend/data/sets/
"""

import argparse
import re
import urllib.request
from pathlib import Path

from .config import load_settings
from .packs import parse_set_file

MTGJSON_SET_URL = "https://mtgjson.com/api/v5/{code}.json"
USER_AGENT = "mtg-pack-simulator/0.1 (praca inzynierska)"
# Kod wydania trafia do nazwy pliku i adresu, więc dopuszczamy tylko litery i cyfry.
SET_CODE_PATTERN = re.compile(r"^[A-Z0-9]{2,6}$")


def download_set(code: str) -> str:
    request = urllib.request.Request(
        MTGJSON_SET_URL.format(code=code),
        headers={"User-Agent": USER_AGENT, "Accept": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=60) as response:
        return response.read().decode("utf-8")


def sync_sets(codes: list[str], sets_dir: Path) -> None:
    sets_dir.mkdir(parents=True, exist_ok=True)
    for raw_code in codes:
        code = raw_code.upper()
        if not SET_CODE_PATTERN.match(code):
            print(f"Pomijam {raw_code}: niepoprawny kod wydania.")
            continue
        text = download_set(code)
        # Walidacja przed zapisem, żeby w katalogu wydań nie wylądował plik, którego aplikacja nie wczyta.
        set_data = parse_set_file(text)
        (sets_dir / f"{code}.json").write_text(text, encoding="utf-8")
        booster_types = ", ".join(set_data.booster or {}) or "brak"
        print(f"Zapisano {code}: {set_data.name}, kart: {len(set_data.cards)}, typy paczek w pliku: {booster_types}.")


def main() -> None:
    parser = argparse.ArgumentParser(prog="python -m app.cli")
    commands = parser.add_subparsers(dest="command", required=True)
    sync_parser = commands.add_parser("sync", help="pobierz pliki wydań z MTGJSON")
    sync_parser.add_argument("codes", nargs="+", metavar="KOD")
    arguments = parser.parse_args()
    if arguments.command == "sync":
        sync_sets(arguments.codes, load_settings().sets_dir)


if __name__ == "__main__":
    main()

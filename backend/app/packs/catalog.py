"""Katalog wydań: wczytuje pliki MTGJSON, sprawdza konfigurację paczek i otwiera paczki silnikiem."""

import logging
from dataclasses import dataclass
from pathlib import Path
from random import Random

from pydantic import ValidationError

from .engine import DrawnCard, open_booster
from .mtgjson import MtgjsonBooster, MtgjsonCard, MtgjsonSet, parse_set_file
from .schemas import Card, CardSet, OpenedPack

logger = logging.getLogger(__name__)

# `default` to zwykła paczka, więc idzie na początek listy typów (frontend wybiera pierwszy typ).
DEFAULT_BOOSTER_TYPE = "default"


class UnknownBoosterError(Exception):
    """Nie ma takiego wydania albo typu paczki w katalogu."""


@dataclass
class LoadedSet:
    data: MtgjsonSet
    boosters: dict[str, MtgjsonBooster]
    cards_by_uuid: dict[str, MtgjsonCard]


def find_booster_problem(booster: MtgjsonBooster, card_uuids: set[str]) -> str | None:
    """Zwraca opis problemu, przez który paczki nie da się losować, albo None, gdy wszystko jest w porządku."""
    if not booster.boosters:
        return "brak wariantów paczki"
    for layout in booster.boosters:
        if layout.weight <= 0:
            return "wariant paczki ma wagę mniejszą niż 1"
        for sheet_name, count in layout.contents.items():
            sheet = booster.sheets.get(sheet_name)
            if sheet is None:
                return f"brak arkusza {sheet_name}"
            # balanceColors (wyrównywanie kolorów) silnik na razie pomija i losuje z arkusza zwykłym sposobem, po wagach.
            # Paczka jest wtedy poprawna, tylko kolory commonów nie są wyrównane.
            if sheet.fixed:
                return f"arkusz {sheet_name} używa fixed (poza zakresem MVP)"
            if not sheet.allow_duplicates and count > len(sheet.cards):
                return f"arkusz {sheet_name} ma za mało kart"
    for sheet_name, sheet in booster.sheets.items():
        if not sheet.cards or any(weight <= 0 for weight in sheet.cards.values()):
            return f"arkusz {sheet_name} jest pusty albo ma wagę mniejszą niż 1"
        if not set(sheet.cards) <= card_uuids:
            return f"arkusz {sheet_name} zawiera karty spoza wydania"
    return None


def build_loaded_set(set_data: MtgjsonSet) -> LoadedSet:
    """Zostawia tylko typy paczek, które silnik umie losować. Pominięte typy trafiają do logu."""
    cards_by_uuid = {card.uuid: card for card in set_data.cards}
    boosters = {}
    for booster_type, booster in (set_data.booster or {}).items():
        problem = find_booster_problem(booster, set(cards_by_uuid))
        if problem:
            logger.warning("Pomijam paczkę %s/%s: %s", set_data.code, booster_type, problem)
        else:
            boosters[booster_type] = booster
    return LoadedSet(data=set_data, boosters=boosters, cards_by_uuid=cards_by_uuid)


class Catalog:
    def __init__(self, sets: list[MtgjsonSet], image_url_template: str) -> None:
        self._image_url_template = image_url_template
        self._sets: dict[str, LoadedSet] = {}
        for set_data in sets:
            loaded = build_loaded_set(set_data)
            if loaded.boosters:
                self._sets[set_data.code] = loaded
            else:
                logger.warning("Pomijam wydanie %s: brak obsługiwanych paczek", set_data.code)

    def list_sets(self) -> list[CardSet]:
        """Wydania od najstarszego, tak jak ukazywały się w sklepach (frontend domyślnie wybiera pierwsze)."""
        by_release = sorted(self._sets.values(), key=lambda loaded: (loaded.data.release_date, loaded.data.code))
        return [self._describe_set(loaded) for loaded in by_release]

    def open_pack(self, set_code: str, booster_type: str, rng: Random) -> OpenedPack:
        loaded = self._sets.get(set_code.upper())
        if loaded is None or booster_type not in loaded.boosters:
            raise UnknownBoosterError(f"There is no {booster_type} booster in set {set_code}.")
        drawn = open_booster(loaded.boosters[booster_type], rng)
        cards = [self._describe_card(loaded.cards_by_uuid[card.uuid], card) for card in drawn]
        return OpenedPack(set_code=loaded.data.code, booster_type=booster_type, cards=cards)

    def open_packs(self, set_code: str, booster_type: str, count: int, rng: Random) -> list[OpenedPack]:
        """Otwiera `count` paczek po kolei. Każda paczka jest losowana niezależnie, z pełnymi arkuszami."""
        return [self.open_pack(set_code, booster_type, rng) for _ in range(count)]

    def _describe_set(self, loaded: LoadedSet) -> CardSet:
        booster_types = sorted(loaded.boosters, key=lambda name: name != DEFAULT_BOOSTER_TYPE)
        # Liczba kart w paczce dla pierwszego typu i jego pierwszego wariantu (tyle pokazuje ekran otwierania).
        first_layout = loaded.boosters[booster_types[0]].boosters[0]
        return CardSet(
            code=loaded.data.code,
            name=loaded.data.name,
            release_year=loaded.data.release_date.year,
            cards_per_pack=sum(first_layout.contents.values()),
            booster_types=booster_types,
        )

    def _describe_card(self, card: MtgjsonCard, drawn: DrawnCard) -> Card:
        return Card(
            uuid=card.uuid,
            name=card.name,
            rarity=card.rarity,
            foil=drawn.foil,
            image_url=self._image_url(card),
            mana_cost=card.mana_cost,
            mana_value=card.mana_value,
            colors=card.colors,
            type=card.type,
        )

    def _image_url(self, card: MtgjsonCard) -> str | None:
        scryfall_id = card.identifiers.scryfall_id
        if not scryfall_id:
            return None
        # Szablon może sięgać po znaki identyfikatora, np. {scryfall_id[0]} to pierwszy znak (ADR-016).
        return self._image_url_template.format(scryfall_id=scryfall_id)


def load_catalog(sets_dir: Path, image_url_template: str) -> Catalog:
    """Wczytuje wszystkie pliki `*.json` z katalogu wydań. Plik z błędem jest pomijany z komunikatem w logu."""
    sets = []
    for path in sorted(sets_dir.glob("*.json")):
        try:
            sets.append(parse_set_file(path.read_text(encoding="utf-8")))
        except ValidationError as error:
            logger.warning("Pomijam plik %s: niepoprawny format MTGJSON (%s)", path.name, error)
    return Catalog(sets, image_url_template)

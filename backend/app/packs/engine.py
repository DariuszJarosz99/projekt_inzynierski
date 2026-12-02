"""Silnik losowania paczek (docs/architecture.md, 3.1).

Czyste funkcje: dostają konfigurację paczki i generator liczb losowych jako argumenty.
Nie czytają plików, nie znają HTTP ani bazy danych (ADR-008).
"""

from dataclasses import dataclass
from random import Random

from .mtgjson import MtgjsonBooster, MtgjsonSheet


@dataclass(frozen=True)
class DrawnCard:
    uuid: str
    foil: bool


def choose_weighted_index(weights: list[int], rng: Random) -> int:
    """Wybiera indeks z prawdopodobieństwem proporcjonalnym do wagi.

    Wagi w MTGJSON są liczbami całkowitymi, więc losujemy liczbę całkowitą z przedziału [0, suma wag)
    i szukamy, w którym „odcinku” skumulowanych wag wypadła. Dzięki liczbom całkowitym nie ma błędów
    zaokrągleń, jakie dają ułamki.
    """
    target = rng.randrange(sum(weights))
    cumulative = 0
    for index, weight in enumerate(weights):
        cumulative += weight
        if target < cumulative:
            return index
    raise ValueError("Wagi muszą być dodatnie.")


def draw_from_sheet(sheet: MtgjsonSheet, count: int, rng: Random) -> list[DrawnCard]:
    """Losuje `count` kart z arkusza. Bez `allowDuplicates` wylosowana karta wypada z puli tej paczki."""
    uuids = list(sheet.cards.keys())
    weights = list(sheet.cards.values())
    drawn = []
    for _ in range(count):
        index = choose_weighted_index(weights, rng)
        drawn.append(DrawnCard(uuid=uuids[index], foil=sheet.foil))
        if not sheet.allow_duplicates:
            del uuids[index]
            del weights[index]
    return drawn


def open_booster(booster: MtgjsonBooster, rng: Random) -> list[DrawnCard]:
    """Losuje wariant paczki według wag, a potem karty z każdego arkusza tego wariantu."""
    layout_weights = [layout.weight for layout in booster.boosters]
    layout = booster.boosters[choose_weighted_index(layout_weights, rng)]
    cards = []
    for sheet_name, count in layout.contents.items():
        cards.extend(draw_from_sheet(booster.sheets[sheet_name], count, rng))
    return cards

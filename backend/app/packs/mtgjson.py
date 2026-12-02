"""Modele Pydantic opisujące te części pliku wydania MTGJSON, z których korzysta aplikacja.

Pozostałe pola pliku (np. ceny, tłumaczenia) Pydantic pomija. Nazwy w pliku są w camelCase,
więc pola mają aliasy (`alias=`), a w kodzie Pythona używamy snake_case.
"""

from datetime import date

from pydantic import BaseModel, Field


class MtgjsonIdentifiers(BaseModel):
    scryfall_id: str | None = Field(default=None, alias="scryfallId")


class MtgjsonCard(BaseModel):
    uuid: str
    name: str
    rarity: str
    mana_cost: str = Field(default="", alias="manaCost")
    mana_value: float = Field(alias="manaValue")
    colors: list[str]
    type: str
    identifiers: MtgjsonIdentifiers


class MtgjsonSheet(BaseModel):
    """Arkusz: pula kart z wagami (uuid karty -> waga)."""

    cards: dict[str, int]
    foil: bool = False
    allow_duplicates: bool = Field(default=False, alias="allowDuplicates")
    balance_colors: bool = Field(default=False, alias="balanceColors")
    fixed: bool = False


class MtgjsonBoosterLayout(BaseModel):
    """Wariant paczki: ile kart z którego arkusza i jaka jest waga wariantu."""

    contents: dict[str, int]
    weight: int


class MtgjsonBooster(BaseModel):
    """Jeden typ paczki (np. `default`)."""

    boosters: list[MtgjsonBoosterLayout]
    sheets: dict[str, MtgjsonSheet]


class MtgjsonSet(BaseModel):
    code: str
    name: str
    release_date: date = Field(alias="releaseDate")
    cards: list[MtgjsonCard]
    booster: dict[str, MtgjsonBooster] | None = None


class MtgjsonSetFile(BaseModel):
    """Cały plik `{KOD}.json`: dane wydania są w polu `data`."""

    data: MtgjsonSet


def parse_set_file(text: str) -> MtgjsonSet:
    """Waliduje tekst pliku MTGJSON. Przy złym formacie rzuca pydantic.ValidationError."""
    return MtgjsonSetFile.model_validate_json(text).data

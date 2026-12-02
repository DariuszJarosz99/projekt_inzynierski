"""Dane zwracane przez API modułu packs. Nazwy typów są te same co w JSDoc w frontend/src/api.js."""

from pydantic import BaseModel, ConfigDict
from pydantic.alias_generators import to_camel


class ApiModel(BaseModel):
    """Wspólna baza: w Pythonie pola w snake_case, w JSON-ie w camelCase (np. image_url -> imageUrl),
    bo tak nazywa pola frontend. FastAPI przy odpowiedzi używa aliasów automatycznie."""

    model_config = ConfigDict(alias_generator=to_camel, populate_by_name=True)


class CardSet(ApiModel):
    code: str
    name: str
    release_year: int
    cards_per_pack: int
    booster_types: list[str]


class Card(ApiModel):
    uuid: str
    name: str
    rarity: str
    foil: bool
    image_url: str | None
    mana_cost: str
    mana_value: float
    colors: list[str]
    type: str


class OpenedPack(ApiModel):
    set_code: str
    booster_type: str
    cards: list[Card]

"""Ustawienia aplikacji. To jedyne miejsce, które czyta zmienne środowiskowe."""

import os
from dataclasses import dataclass
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parent.parent

# Obraz w rozmiarze „normal” (488 × 680 px) z serwera obrazów Scryfall.
# Katalogi to pierwszy i drugi znak identyfikatora karty (ADR-016).
DEFAULT_IMAGE_URL_TEMPLATE = (
    "https://cards.scryfall.io/normal/front/{scryfall_id[0]}/{scryfall_id[1]}/{scryfall_id}.jpg"
)


@dataclass(frozen=True)
class Settings:
    sets_dir: Path
    image_url_template: str


def load_settings() -> Settings:
    return Settings(
        sets_dir=Path(os.environ.get("MTG_SETS_DIR", BACKEND_DIR / "data" / "sets")),
        image_url_template=os.environ.get("MTG_IMAGE_URL_TEMPLATE", DEFAULT_IMAGE_URL_TEMPLATE),
    )

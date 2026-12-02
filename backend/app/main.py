"""Składanie aplikacji. Uruchomienie (z katalogu backend):

    uvicorn app.main:create_app --factory --port 8000
"""

from random import Random, SystemRandom

from fastapi import FastAPI

from . import packs
from .config import Settings, load_settings


def create_app(
    settings: Settings | None = None,
    catalog: packs.Catalog | None = None,
    rng: Random | None = None,
) -> FastAPI:
    """Tworzy aplikację. Testy podają własny katalog i generator z ziarnem, produkcja używa domyślnych."""
    settings = settings or load_settings()
    app = FastAPI(title="Symulator paczek MTG")
    app.state.catalog = catalog or packs.load_catalog(settings.sets_dir, settings.image_url_template)
    # Generator systemu operacyjnego: wyników nie da się przewidzieć (ADR-008).
    app.state.rng = rng or SystemRandom()
    app.include_router(packs.router, prefix="/api")
    return app

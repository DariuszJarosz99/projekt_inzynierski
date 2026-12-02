from pathlib import Path

import pytest

from app.packs import Catalog, load_catalog

TEST_SETS_DIR = Path(__file__).parent / "data"
TEST_IMAGE_URL_TEMPLATE = "https://images.test/{scryfall_id[0]}/{scryfall_id}.jpg"


@pytest.fixture
def catalog() -> Catalog:
    return load_catalog(TEST_SETS_DIR, TEST_IMAGE_URL_TEMPLATE)

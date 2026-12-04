from random import Random

import pytest

from app.packs import Catalog, UnknownBoosterError, load_catalog
from conftest import TEST_IMAGE_URL_TEMPLATE, TEST_SETS_DIR


def test_lists_set_with_booster_types(catalog: Catalog) -> None:
    [card_set] = catalog.list_sets()
    assert card_set.code == "SAM"
    assert card_set.release_year == 2026
    assert card_set.booster_types == ["default", "balanced"]
    assert card_set.cards_per_pack == 5


def test_balance_colors_sheet_is_drawn_by_weights(catalog: Catalog) -> None:
    # Arkusz z balanceColors losujemy jak każdy inny: 3 różne commony, bez wyrównywania kolorów.
    pack = catalog.open_pack("SAM", "balanced", Random(3))
    assert sorted(card.uuid for card in pack.cards) == ["sam-c1", "sam-c2", "sam-c3"]


def test_booster_with_fixed_sheet_is_skipped(tmp_path) -> None:
    sample = (TEST_SETS_DIR / "SAM.json").read_text(encoding="utf-8")
    (tmp_path / "SAM.json").write_text(sample.replace('"balanceColors": true', '"fixed": true'), encoding="utf-8")
    catalog = load_catalog(tmp_path, TEST_IMAGE_URL_TEMPLATE)
    assert catalog.list_sets()[0].booster_types == ["default"]


def test_opened_pack_has_card_details_and_image_urls(catalog: Catalog) -> None:
    pack = catalog.open_pack("SAM", "default", Random(5))
    assert pack.set_code == "SAM"
    assert len(pack.cards) == 5
    for card in pack.cards:
        if card.uuid == "sam-c4":
            assert card.image_url is None  # karta bez identyfikatora Scryfall
        else:
            assert card.image_url.startswith("https://images.test/")


def test_image_url_is_built_from_scryfall_id(catalog: Catalog) -> None:
    for seed in range(20):
        for card in catalog.open_pack("SAM", "default", Random(seed)).cards:
            if card.uuid == "sam-r1":
                assert card.image_url == "https://images.test/d/d4000000-0000-0000-0000-000000000004.jpg"
                return
    pytest.fail("Karta sam-r1 nie wypadła w 20 paczkach.")


def test_open_packs_returns_independent_packs(catalog: Catalog) -> None:
    packs = catalog.open_packs("SAM", "default", 4, Random(9))
    assert len(packs) == 4
    # Każda paczka ma pełny skład, więc brak duplikatów w jednej paczce nie „wyczerpuje” arkusza na kolejne.
    assert all(len(pack.cards) == 5 for pack in packs)


def test_set_code_is_case_insensitive(catalog: Catalog) -> None:
    assert catalog.open_pack("sam", "default", Random(0)).set_code == "SAM"


@pytest.mark.parametrize(("set_code", "booster_type"), [("XYZ", "default"), ("SAM", "nope")])
def test_unknown_set_or_booster_raises(catalog: Catalog, set_code: str, booster_type: str) -> None:
    with pytest.raises(UnknownBoosterError):
        catalog.open_pack(set_code, booster_type, Random(0))


def test_sets_are_listed_from_oldest_release(tmp_path) -> None:
    sample = (TEST_SETS_DIR / "SAM.json").read_text(encoding="utf-8")
    (tmp_path / "SAM.json").write_text(sample, encoding="utf-8")
    # Kopia wydania z innym kodem i wcześniejszą datą; nazwa pliku jest alfabetycznie późniejsza.
    older = sample.replace('"code": "SAM"', '"code": "ZZZ"').replace('"releaseDate": "2026-12-02"', '"releaseDate": "1993-08-05"')
    (tmp_path / "ZZZ.json").write_text(older, encoding="utf-8")
    catalog = load_catalog(tmp_path, TEST_IMAGE_URL_TEMPLATE)
    assert [card_set.code for card_set in catalog.list_sets()] == ["ZZZ", "SAM"]


def test_broken_file_is_skipped(tmp_path) -> None:
    (tmp_path / "SAM.json").write_text((TEST_SETS_DIR / "SAM.json").read_text(encoding="utf-8"), encoding="utf-8")
    (tmp_path / "BAD.json").write_text('{"data": {"code": "BAD"}}', encoding="utf-8")
    catalog = load_catalog(tmp_path, TEST_IMAGE_URL_TEMPLATE)
    assert [card_set.code for card_set in catalog.list_sets()] == ["SAM"]

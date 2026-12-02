from collections import Counter
from random import Random

from app.packs.engine import choose_weighted_index, draw_from_sheet, open_booster
from app.packs.mtgjson import MtgjsonBooster, MtgjsonSheet


def make_sheet(cards: dict[str, int], foil: bool = False, allow_duplicates: bool = False) -> MtgjsonSheet:
    return MtgjsonSheet.model_validate({"cards": cards, "foil": foil, "allowDuplicates": allow_duplicates})


def test_same_seed_gives_same_pack() -> None:
    booster = MtgjsonBooster.model_validate({
        "boosters": [{"contents": {"main": 3}, "weight": 1}],
        "sheets": {"main": {"cards": {"a": 1, "b": 2, "c": 3, "d": 4}}},
    })
    assert open_booster(booster, Random(7)) == open_booster(booster, Random(7))


def test_weights_decide_how_often_index_is_chosen() -> None:
    rng = Random(1)
    counts = Counter(choose_weighted_index([1, 3], rng) for _ in range(20_000))
    # Oczekiwane 25% i 75%; przy stałym ziarnie wynik jest zawsze ten sam, margines to ok. 1 punkt procentowy.
    assert abs(counts[1] / 20_000 - 0.75) < 0.01


def test_sheet_without_duplicates_never_repeats_a_card() -> None:
    sheet = make_sheet({"a": 5, "b": 1, "c": 1, "d": 1})
    for seed in range(50):
        uuids = [card.uuid for card in draw_from_sheet(sheet, 4, Random(seed))]
        assert sorted(uuids) == ["a", "b", "c", "d"]


def test_sheet_with_duplicates_can_repeat_a_card() -> None:
    sheet = make_sheet({"a": 1}, allow_duplicates=True)
    assert [card.uuid for card in draw_from_sheet(sheet, 3, Random(0))] == ["a", "a", "a"]


def test_cards_from_foil_sheet_are_marked_as_foil() -> None:
    booster = MtgjsonBooster.model_validate({
        "boosters": [{"contents": {"normal": 1, "shiny": 1}, "weight": 1}],
        "sheets": {"normal": {"cards": {"a": 1}}, "shiny": {"cards": {"b": 1}, "foil": True}},
    })
    cards = open_booster(booster, Random(0))
    assert [(card.uuid, card.foil) for card in cards] == [("a", False), ("b", True)]


def test_layout_is_chosen_by_weight() -> None:
    booster = MtgjsonBooster.model_validate({
        "boosters": [
            {"contents": {"main": 1}, "weight": 1},
            {"contents": {"main": 2}, "weight": 3},
        ],
        "sheets": {"main": {"cards": {"a": 1}, "allowDuplicates": True}},
    })
    rng = Random(3)
    sizes = Counter(len(open_booster(booster, rng)) for _ in range(20_000))
    assert abs(sizes[2] / 20_000 - 0.75) < 0.01

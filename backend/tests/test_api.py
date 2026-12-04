from random import Random

import pytest
from fastapi.testclient import TestClient

from app.main import create_app
from app.packs import Catalog
from app.packs.router import MAX_PACKS_PER_REQUEST


@pytest.fixture
def client(catalog: Catalog) -> TestClient:
    return TestClient(create_app(catalog=catalog, rng=Random(42)))


def test_get_sets_returns_camel_case_fields(client: TestClient) -> None:
    response = client.get("/api/sets")
    assert response.status_code == 200
    assert response.json() == [{
        "code": "SAM",
        "name": "Wydanie przykładowe",
        "releaseYear": 2026,
        "cardsPerPack": 5,
        "boosterTypes": ["default", "balanced"],
    }]


def test_open_without_count_returns_one_pack(client: TestClient) -> None:
    response = client.post("/api/sets/SAM/boosters/default/open")
    assert response.status_code == 200
    [pack] = response.json()
    assert pack["setCode"] == "SAM"
    assert pack["boosterType"] == "default"
    assert len(pack["cards"]) == 5
    assert set(pack["cards"][0]) == {
        "uuid", "name", "rarity", "foil", "imageUrl", "manaCost", "manaValue", "colors", "type",
    }


def test_open_with_count_returns_that_many_packs(client: TestClient) -> None:
    response = client.post("/api/sets/SAM/boosters/default/open", params={"count": 3})
    assert response.status_code == 200
    packs = response.json()
    assert len(packs) == 3
    assert all(len(pack["cards"]) == 5 for pack in packs)


@pytest.mark.parametrize("count", [0, -1, MAX_PACKS_PER_REQUEST + 1, "abc"])
def test_open_with_invalid_count_returns_422(client: TestClient, count: object) -> None:
    response = client.post("/api/sets/SAM/boosters/default/open", params={"count": count})
    assert response.status_code == 422


def test_open_with_max_count_is_allowed(client: TestClient) -> None:
    response = client.post("/api/sets/SAM/boosters/default/open", params={"count": MAX_PACKS_PER_REQUEST})
    assert response.status_code == 200
    assert len(response.json()) == MAX_PACKS_PER_REQUEST


def test_open_unknown_booster_returns_404_with_polish_message(client: TestClient) -> None:
    response = client.post("/api/sets/SAM/boosters/nope/open")
    assert response.status_code == 404
    assert response.json()["detail"] == "There is no nope booster in set SAM."

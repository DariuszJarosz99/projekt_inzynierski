from typing import Annotated

from fastapi import APIRouter, HTTPException, Query, status

from .catalog import UnknownBoosterError
from .deps import CatalogDep, RngDep
from .schemas import CardSet, OpenedPack

router = APIRouter(tags=["packs"])

# Najwięcej paczek w jednym zapytaniu: 36 boxów po 36 paczek, czyli największe zamówienie z ekranu otwierania.
# Limit chroni serwer przed zapytaniem typu count=1000000 (ADR-017).
MAX_PACKS_PER_REQUEST = 36 * 36


@router.get("/sets", response_model=list[CardSet])
def list_sets(catalog: CatalogDep) -> list[CardSet]:
    return catalog.list_sets()


# Tymczasowo w module packs: bez logowania i bez zapisu w historii (ADR-016).
# Gdy powstaną moduły accounts i openings, endpoint przejdzie do openings pod tym samym adresem.
@router.post("/sets/{set_code}/boosters/{booster_type}/open", response_model=list[OpenedPack])
def open_packs(
    set_code: str,
    booster_type: str,
    catalog: CatalogDep,
    rng: RngDep,
    count: Annotated[int, Query(ge=1, le=MAX_PACKS_PER_REQUEST)] = 1,
) -> list[OpenedPack]:
    try:
        return catalog.open_packs(set_code, booster_type, count, rng)
    except UnknownBoosterError as error:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=str(error)) from error

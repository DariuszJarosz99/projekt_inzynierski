"""Zależności FastAPI modułu packs. Katalog i generator ustawia main.py w app.state przy tworzeniu aplikacji."""

from random import Random
from typing import Annotated

from fastapi import Depends, Request

from .catalog import Catalog


def get_catalog(request: Request) -> Catalog:
    return request.app.state.catalog


def get_rng(request: Request) -> Random:
    return request.app.state.rng


CatalogDep = Annotated[Catalog, Depends(get_catalog)]
RngDep = Annotated[Random, Depends(get_rng)]

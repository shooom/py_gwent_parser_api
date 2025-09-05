from fastapi import APIRouter, Depends

from src.app.domains.decks.model import DeckModel
from src.app.domains.decks.schemas import ImportDeckRequest, DeckResponse
from src.app.domains.decks.service import DeckService
from src.app.api.dependencies import get_deck_service

router = APIRouter()


@router.post("/import", response_model=DeckModel, summary="Import a deck by external deck_id")
def import_deck(payload: ImportDeckRequest, service: DeckService = Depends(get_deck_service)):
    return service.import_by_guide_id(payload.guide_id)


@router.post("", response_model=DeckModel, summary="Create a deck manually")
def create_deck(deck: DeckModel, service: DeckService = Depends(get_deck_service)):
    return service.create(deck)


@router.get("/{deck_id}", response_model=DeckModel, summary="Get a deck by id")
def get_deck(deck_id: int, service: DeckService = Depends(get_deck_service)):
    return service.get_deck_by_id(deck_id)


@router.get("/{deck_id}/view", response_model=DeckResponse, summary="Get a deck view by id")
def view_deck(deck_id: int, service: DeckService = Depends(get_deck_service)):
    return service.get_deck_view_by_id(deck_id)

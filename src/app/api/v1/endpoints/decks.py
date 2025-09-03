from fastapi import APIRouter

from src.app.models.decks import DeckModel
from src.app.schemas.decks import ImportDeckRequest, DeckResponse
from src.app.services.deck_service import DeckService

router = APIRouter()
service = DeckService()


@router.post("/import", response_model=DeckModel, summary="Import a deck by external deck_id")
def import_deck(payload: ImportDeckRequest):
    return service.import_by_guide_id(payload.guide_id)


@router.post("", response_model=DeckModel, summary="Create a deck manually")
def create_deck(deck: DeckModel):
    return service.create(deck)


@router.get("/{deck_id}", response_model=DeckModel, summary="Get a deck by id")
def get_deck(deck_id: int):
    return service.get_deck_by_id(deck_id)


@router.get("/{deck_id}/view", response_model=DeckResponse, summary="Get a deck view by id")
def view_deck(deck_id: int):
    return service.get_deck_view_by_id(deck_id)

from fastapi import APIRouter

from src.app.models.decks import DeckModel
from src.app.schemas.decks import ImportDeckRequest
from src.app.services.deck_service import DeckService

router = APIRouter()
service = DeckService()


@router.post("/import", response_model=DeckModel, summary="Import a deck by external deck_id")
def import_deck(payload: ImportDeckRequest):
    return service.import_by_guide_id(payload.guide_id)


@router.post("", response_model=DeckModel, summary="Create a deck manually")
def create_deck(deck: DeckModel):
    return service.create(deck)

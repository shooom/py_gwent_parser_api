from fastapi import APIRouter

from src.app.models.cards import CardModel
from src.app.schemas.cards import CardSource
from src.app.schemas.refresh import RefreshSummary
from src.app.services.cards_service import CardService

router = APIRouter()

service = CardService()


@router.get("/{card_id}", response_model=CardModel, summary="Get card by id from repository or source")
def get_card(card_id: int):
    return service.get_card_by_id(card_id)


@router.get("/{card_id}/original", response_model=CardSource, summary="Get original Gwent card by id")
def get_original_card(card_id: int):
    return service.get_original_card_by_id(card_id)


@router.post("/refresh", response_model=RefreshSummary, summary="Refresh and cache all cards from Gwent API grouped by availability")
def refresh_cards():
    """Loads cards for each Availability value and saves/updates them in the local repository.
    Returns operation summary with processed counts.
    """
    return service.refresh_all()

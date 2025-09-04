from fastapi import APIRouter, Depends

from src.app.domains.cards.model import CardModel
from src.app.domains.cards.schemas import CardSource, RefreshSummary
from src.app.domains.cards.service import CardService
from src.app.api.dependencies import get_card_service

router = APIRouter()


@router.get("/{card_id}", response_model=CardModel, summary="Get card by id from repository or source")
def get_card(card_id: int, service: CardService = Depends(get_card_service)):
    return service.get_card_by_id(card_id)


@router.get("/{card_id}/original", response_model=CardSource, summary="Get original Gwent card by id")
def get_original_card(card_id: int, service: CardService = Depends(get_card_service)):
    return service.get_original_card_by_id(card_id)


@router.post("/refresh", response_model=RefreshSummary,
             summary="Refresh and cache all cards from Gwent API grouped by availability")
def refresh_cards(service: CardService = Depends(get_card_service)):
    """Loads cards for each Availability value and saves/updates them in the local repository.
    Returns operation summary with processed counts.
    """
    return service.refresh_all()

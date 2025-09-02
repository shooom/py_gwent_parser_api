from fastapi import APIRouter

from src.app.models.cards import CardModel
from src.app.schemas.cards import CardSource
from src.app.services.cards_service import CardService

router = APIRouter()

service = CardService()


@router.get("/{card_id}", response_model=CardModel, summary="Get card by id from repository or source")
def get_card(card_id: int):
    return service.get_card_by_id(card_id)


@router.get("/{card_id}/original", response_model=CardSource, summary="Get original Gwent card by id")
def get_original_card(card_id: int):
    return service.get_original_card_by_id(card_id)

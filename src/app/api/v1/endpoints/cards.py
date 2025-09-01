from fastapi import APIRouter

from app.schemas.cards import CardSource
from app.services.cards_service import get_original_card_by_id

router = APIRouter()


@router.get("/{card_id}/original", response_model=CardSource, summary="Get original Gwent card by id")
def get_original_card(card_id: int):
    return get_original_card_by_id(card_id)

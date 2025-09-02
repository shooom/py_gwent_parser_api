from fastapi import HTTPException
from typing import List

import logging

from src.app.enums.filter_enums import CardType, DeckRules, Faction
from src.app.services.cards_service import CardService
from src.app.models.cards import CardModel
from src.app.schemas.decks import DeckResponse

logger = logging.getLogger(__name__)


class DeckValidator:
    def __init__(self, card_service: CardService):
        self._cards = card_service

    def validate_view(self, view: DeckResponse) -> None:
        # Use already fetched cards and parts from DeckResponse without repository calls
        cards = view.cards
        self._check_min_cards_view(cards)
        self._check_min_units(cards)
        self._check_provisions(cards)
        self._validate_leader_view(view.faction, view.leader)
        self._validate_stratagem_view(view.faction, view.stratagem, view.leader)
        # TODO: For Bronze cards, a maximum of two copies of a card.
        # TODO: For Gold cards one copy each.
        self._check_factions_view(view.faction, cards)

    # Steps
    def _check_min_cards_view(self, cards: List[CardModel]) -> None:
        if len(cards) < DeckRules.MIN_CARDS.value:
            raise HTTPException(status_code=400, detail=f"Deck must contain at least {DeckRules.MIN_CARDS.value} cards")

    def _check_min_units(self, cards: List[CardModel]) -> None:
        unit_count = sum(1 for c in cards if (c.type or "").lower() == CardType.UNIT.gwent_name)
        if unit_count < DeckRules.MIN_UNITS.value:
            raise HTTPException(status_code=400,
                                detail=f"Deck must contain at least {DeckRules.MIN_UNITS.value} unit cards")

    def _check_provisions(self, cards: List[CardModel]) -> None:
        total_prov = sum(c.provisions_cost for c in cards)
        if total_prov > DeckRules.MAX_PROVISIONS.value:
            raise HTTPException(status_code=400,
                                detail=f"Total provision cost must be ≤ {DeckRules.MAX_PROVISIONS.value} (Now it is {total_prov})")

    def _validate_leader_view(self, deck_faction: str, leader: CardModel) -> None:
        if leader.type != CardType.LEADER.gwent_name:
            raise HTTPException(status_code=400, detail="leader must be a Leader card")
        if leader.faction != deck_faction:
            raise HTTPException(status_code=400, detail="Leader faction must match deck faction")

    def _is_valid_faction(self, deck_faction: str, card: CardModel) -> bool:
        logger.info(f"Card's with id {card.id} faction is {card.faction}; Deck's faction is {deck_faction}")
        return (card.faction in {deck_faction, Faction.NEUTRAL.gwent_name}
                or [secondary_faction for secondary_faction in card.secondary_factions if
                    secondary_faction in {deck_faction, Faction.NEUTRAL.gwent_name}] is not None)

    def _check_factions_view(self, deck_faction: str, cards: List[CardModel]) -> None:
        for card in cards:
            if not self._is_valid_faction(deck_faction, card):
                raise HTTPException(status_code=400,
                                    detail="All non-leader cards must be of the same faction as the deck or neutral")

    def _validate_stratagem_view(self, deck_faction: str, stratagem: CardModel, leader: CardModel) -> None:
        if stratagem.type != CardType.TACTIC.gwent_name:
            raise HTTPException(status_code=400, detail="Stratagem must be of type tactic")

        if not self._is_valid_faction(deck_faction, stratagem):
            raise HTTPException(status_code=400, detail="Stratagem faction must be deck faction or neutral")
        if stratagem.id == leader.id:
            raise HTTPException(status_code=400, detail="Invalid stratagem")

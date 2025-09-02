from typing import Optional

from src.app.clients.gwent_client import GwentClient
from src.app.models.decks import DeckModel
from src.app.schemas.decks import GwentGuide, DeckResponse
from src.app.services.cards_service import CardService
from src.app.services.deck_repository import deck_repository as default_repo, deck_repository
from src.app.services.deck_validator import DeckValidator


class DeckService:
    def __init__(self, client: Optional[GwentClient] = None, deck_repo=None,
                 card_service: Optional[CardService] = None):
        self._client = client or GwentClient()
        self._repo = deck_repo or default_repo
        self._cards = card_service or CardService()
        self._validator = DeckValidator(self._cards)

    def create(self, deck: DeckModel) -> DeckModel:
        # Build a DeckResponse view to validate with already fetched cards
        deck_view = self._deck_view(deck)
        self._validator.validate_view(deck_view)
        return self._repo.put(deck)

    def import_by_guide_id(self, deck_id: int) -> DeckModel:
        # fetch and normalize using a client
        guide = self._client.fetch_deck(deck_id)
        deck_model = self._normalize_external_deck(guide)
        # validate and save
        deck_view = self._deck_view(deck_model)
        self._validator.validate_view(deck_view)
        return self._repo.put(deck_model)

    def _deck_view(self, deck: DeckModel) -> DeckResponse:
        return DeckResponse(
            name=deck.name,
            faction=deck.faction,
            leader=self._cards.get_card_by_id(deck.leader_id),
            stratagem=self._cards.get_card_by_id(deck.stratagem_id),
            cards=self._cards.get_cards_by_ids(deck.card_ids)
        )

    def _normalize_external_deck(self, guide: GwentGuide) -> DeckModel:
        leader_id = guide.deck.leader.id
        stratagem_id = guide.deck.stratagem.id
        card_id_list = [id for id in guide.deck.cards if id not in (leader_id, stratagem_id)]

        return DeckModel(
            name=str(guide.name),
            faction=guide.deck.faction.gwent_name,
            leader_id=leader_id,
            stratagem_id=stratagem_id,
            card_ids=card_id_list
        )

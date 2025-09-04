from typing import Optional

from src.app.clients.gwent_client import GwentClient
from src.app.core.exceptions import DeckModelValidationError, NotFoundError
from src.app.domains.decks.model import DeckModel
from src.app.domains.decks.schemas import DeckResponse, GwentGuide
from src.app.enums.filter_enums import Faction
from src.app.domains.cards.service import CardService
from src.app.domains.decks.repository import deck_repository as default_repo
from src.app.domains.decks.validator import DeckValidator


class DeckService:
    def __init__(self, client: Optional[GwentClient] = None, deck_repo=None,
                 card_service: Optional[CardService] = None):
        self._client = client or GwentClient()
        self._repo = deck_repo or default_repo
        self._cards = card_service or CardService()
        self._validator = DeckValidator(self._cards)

    def get_deck_by_id(self, deck_id: int) -> DeckModel:
        deck = self._repo.get(deck_id)
        if deck is None:
            raise NotFoundError(resource="Deck", id=deck_id)
        return deck

    def get_deck_view_by_id(self, deck_id: int) -> DeckResponse:
        deck = self.get_deck_by_id(deck_id)
        view = self._deck_view(deck)
        return view

    def create(self, deck: DeckModel) -> DeckModel:
        # Validate DeckModel-specific inputs at service level
        self._validate_model_input(deck)

        # Build a DeckResponse view to validate with already fetched cards
        deck_view = self._deck_view(deck)
        self._validator.validate_view(deck_view)
        return self._repo.put(deck)

    def _validate_model_input(self, deck: DeckModel) -> None:
        """Service-level validations complementing Pydantic's checks.
        Raises DeckModelValidationError with readable messages.
        """
        # faction not empty and must be a valid Faction
        if not deck.faction or not str(deck.faction).strip():
            raise DeckModelValidationError("faction must be provided")

        valid_factions = {member.gwent_name for member in Faction}
        if deck.faction not in valid_factions:
            raise DeckModelValidationError(
                f"faction must be one of: {sorted(valid_factions)}")

    def import_by_guide_id(self, deck_id: int) -> DeckModel:
        # fetch and normalize using a client
        try:
            guide = self._client.fetch_deck(deck_id)
        except Exception:
            raise NotFoundError(resource="Deck", id=deck_id)
        deck_model = self._normalize_external_deck(guide)
        # validate and save
        deck_view = self._deck_view(deck_model)
        self._validator.validate_view(deck_view)
        return self._repo.put(deck_model)

    def _deck_view(self, deck: DeckModel) -> DeckResponse:
        return DeckResponse(
            id=deck.id or None,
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
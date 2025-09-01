from typing import Optional

from fastapi import HTTPException

from src.app.clients.gwent_client import GwentClient
from src.app.schemas.cards import CardSource

_client = GwentClient()


class CardService:
    def __init__(self, client: Optional[GwentClient] = None, repository=None):
        from src.app.services.cards_repository import cards_repository as default_repo
        self._client = client or GwentClient()
        self._repo = repository or default_repo

    def get_original_card_by_id(self, card_id: int) -> CardSource:
        """Fetches the original card from the external source and stores it in the repository."""
        source = self._client.get_card_source(card_id)
        card = CardSource(**source)
        self._repo.put(card)
        return card

    def get_card_by_id(self, card_id: int) -> CardSource:
        """Returns card by id from the repository, if absent tries to load it; if still not found -> 404."""
        cached: Optional[CardSource] = self._repo.get(card_id)
        if cached is not None:
            return cached
        try:
            return self.get_original_card_by_id(card_id)
        except Exception:
            # Normalize any not-found or client errors to 404 per requirements
            raise HTTPException(status_code=404, detail="Card not found")

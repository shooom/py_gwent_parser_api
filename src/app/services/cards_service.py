from typing import Optional

import logging
from fastapi import HTTPException

from src.app.clients.gwent_client import GwentClient
from src.app.models.cards import CardModel
from src.app.schemas.cards import CardSource
from src.app.services.cards_repository import cards_repository as default_repo
from src.app.services.category_repository import category_repository as default_category_repo
from src.app.services.card_mapping import map_card_source_to_model
from src.app.services.category_service import fill_categories as fill_categories_util

logger = logging.getLogger(__name__)

_client = GwentClient()


class CardService:
    def __init__(
            self,
            client: Optional[GwentClient] = None,
            card_repo=None,
            category_repo=None):

        self._client = client or GwentClient()
        self._card_repo = card_repo or default_repo
        self._category_repo = category_repo or default_category_repo

    def get_original_card_by_id(self, card_id: int) -> CardSource:
        source = self._client.get_card_source(card_id)
        card_source = CardSource(**source)

        fill_categories_util(card_source)
        card_model = map_card_source_to_model(card_source)
        self._card_repo.put(card_model)

        return card_source

    def get_card_by_id(self, card_id: int) -> CardModel:
        cached: Optional[CardModel] = self._card_repo.get(card_id)
        if cached is not None:
            return cached
        try:
            self.get_original_card_by_id(card_id)
            return self._card_repo.get(card_id)
        except Exception:
            raise HTTPException(status_code=404, detail="Card not found")

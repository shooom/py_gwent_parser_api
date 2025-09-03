from typing import Optional, Dict, Iterable, List

import logging
from src.app.core.exceptions import NotFoundError

from src.app.clients.gwent_client import GwentClient
from src.app.enums.filter_enums import Availability, CardType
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

    def _process_sources(self, sources, force_update: bool = False) -> tuple[int, int]:
        """Common loop to map, save, and count processed/saved cards."""
        count = 0
        saved = 0
        for src in sources:
            try:
                card_source = CardSource(**src)
                fill_categories_util(card_source)
                card_model = map_card_source_to_model(card_source)

                existing = self._card_repo.get(card_model.id)
                if existing is None or force_update or existing != card_model:
                    self._card_repo.put(card_model)
                    saved += 1

                count += 1
            except Exception as e:
                logger.exception("Error processing card id=%s: %s", src.get("id"), e)
                continue
        return count, saved

    def _fetch_and_process(self, label: str, fetch_fn, force_update: bool, availability_counts: Dict[str, int]) -> tuple[int, int]:
        """Fetch sources via given callable and process them. Updates availability_counts[label]."""
        try:
            sources = fetch_fn()
        except Exception as e:
            logger.exception("Failed to load cards for %s: %s", label, e)
            availability_counts[label] = 0
            return 0, 0

        count, saved = self._process_sources(sources, force_update)
        availability_counts[label] = count
        logger.info("Loaded %d cards for %s; saved/updated: %d", count, label, saved)
        return count, saved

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
            raise NotFoundError(resource="Card", id=card_id)

    def refresh_all(self, force_update: bool = False) -> Dict[str, object]:
        """Iterate over all Availability values, fetch, map, and save cards.
        Returns a summary dict with processed counts.
        """
        logger.info("Starting cards refresh across all Availability values")
        availability_counts: Dict[str, int] = {}
        total_processed = 0
        total_saved = 0

        for avail in Availability:
            count, saved = self._fetch_and_process(
                avail.name,
                lambda a=avail: self._client.search_by_availability(a.gwent_number),
                force_update,
                availability_counts,
            )
            total_processed += count
            total_saved += saved

        # Additionally, load leaders
        leaders_count, leaders_saved = self._fetch_and_process(
            CardType.LEADER.name,
            lambda: self._client.search_by_type(CardType.LEADER.gwent_number),
            force_update,
            availability_counts,
        )
        total_processed += leaders_count
        total_saved += leaders_saved

        logger.info("Finished cards refresh. Total processed: %d; total saved/updated: %d", total_processed, total_saved)
        return {
            "processed": total_processed,
            "availability": availability_counts,
        }

    def get_cards_by_ids(self, card_ids: Iterable[int]) -> List[CardModel]:
        return self._card_repo.get_by_list_ids(card_ids)

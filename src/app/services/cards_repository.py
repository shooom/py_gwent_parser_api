from threading import RLock
from typing import Dict, Optional, List, Iterable

from src.app.models.cards import CardModel


class InMemoryCardsRepository:
    def __init__(self):
        self._store: Dict[int, CardModel] = {}
        self._lock = RLock()

    def put(self, card: CardModel) -> None:
        with self._lock:
            self._store[card.id] = card

    def get(self, card_id: int) -> Optional[CardModel]:
        with self._lock:
            return self._store.get(card_id)

    def get_by_list_ids(self, card_ids: List[int]) -> List[CardModel]:
        """Return cards for given ids preserving input order.
        Before returning, ensure that all requested ids exist; otherwise raise ValueError.
        """
        with self._lock:
            missing_ids = [card_id for card_id in card_ids if card_id not in self._store]
            if missing_ids:
                raise ValueError(f"Cards not found for ids: {missing_ids}")
            return [self._store[cid] for cid in card_ids]

    def bulk_put(self, cards: Dict[int, CardModel]) -> None:
        with self._lock:
            self._store.update(cards)

    def all(self) -> Dict[int, CardModel]:
        with self._lock:
            return dict(self._store)


cards_repository = InMemoryCardsRepository()

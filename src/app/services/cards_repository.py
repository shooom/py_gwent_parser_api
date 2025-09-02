from threading import RLock
from typing import Dict, Optional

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

    def bulk_put(self, cards: Dict[int, CardModel]) -> None:
        with self._lock:
            self._store.update(cards)

    def all(self) -> Dict[int, CardModel]:
        with self._lock:
            return dict(self._store)


cards_repository = InMemoryCardsRepository()

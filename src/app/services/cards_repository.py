from threading import RLock
from typing import Dict, Optional

from src.app.schemas.cards import CardSource


class InMemoryCardsRepository:
    """
    Simple in-memory repository that stores CardSource by id.
    Thread-safe for basic get/set operations.
    """

    def __init__(self):
        self._store: Dict[int, CardSource] = {}
        self._lock = RLock()

    def put(self, card: CardSource) -> None:
        with self._lock:
            self._store[card.id] = card

    def get(self, card_id: int) -> Optional[CardSource]:
        with self._lock:
            return self._store.get(card_id)

    def bulk_put(self, cards: Dict[int, CardSource]) -> None:
        with self._lock:
            self._store.update(cards)

    def all(self) -> Dict[int, CardSource]:
        with self._lock:
            return dict(self._store)

cards_repository = InMemoryCardsRepository()

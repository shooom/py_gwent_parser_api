from typing import Dict, Optional

from src.app.domains.decks.model import DeckModel


class DeckRepository:
    def __init__(self):
        self._store: Dict[int, DeckModel] = {}
        self._next_id: int = 1

    def next_id(self) -> int:
        nid = self._next_id
        self._next_id += 1
        return nid

    def put(self, deck: DeckModel) -> DeckModel:
        internal_id = self.next_id()
        deck.id = internal_id
        self._store[internal_id] = deck
        return deck

    def get(self, internal_id: int) -> Optional[DeckModel]:
        return self._store.get(internal_id)

    def all(self) -> Dict[int, DeckModel]:
        return dict(self._store)


deck_repository = DeckRepository()

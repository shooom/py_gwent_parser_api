from threading import RLock
from typing import Dict, Mapping


class CategoryRepository:
    def __init__(self):
        self._store: Dict[int, str] = {}
        self._lock = RLock()

    def put(self, category_id: int, category: str) -> None:
        with self._lock:
            self._store[category_id] = category

    def put_bulk(self, categories: Mapping[int, str]) -> None:
        if not categories:
            return
        with self._lock:
            for k, v in categories.items():
                self._store[k] = v

    def get(self, category_id: int) -> str:
        with self._lock:
            return self._store.get(category_id)

    def all(self) -> Dict[int, str]:
        with self._lock:
            return dict(self._store)


category_repository = CategoryRepository()

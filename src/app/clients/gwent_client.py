from typing import Any, Dict

import httpx


class GwentClient:
    BASE_URL = "https://www.playgwent.com"
    SEARCH_PATH = "/en/decks/builder/api/search"

    def __init__(self, timeout: float = 10.0):
        self._timeout = timeout

    def get_card_source(self, card_id: int) -> Dict[str, Any]:
        params = {"id": card_id}
        resp = httpx.get(f"{self.BASE_URL}{self.SEARCH_PATH}", params=params, timeout=self._timeout)
        resp.raise_for_status()
        payload = resp.json()
        if not payload:
            raise ValueError("Card not found")
        card = payload[0]
        return card["_source"]

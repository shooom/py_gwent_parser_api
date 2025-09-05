from typing import Any, Dict, List

from src.app.domains.decks.schemas import GwentGuide

import httpx


class GwentClient:
    BASE_URL = "https://www.playgwent.com"
    SEARCH_PATH = "/en/decks/builder/api/search"
    DECK_GUIDE_PATH = "/en/decks/api/guides/"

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

    def _search_sources(self, params: Dict[str, Any]) -> List[Dict[str, Any]]:
        """Internal helper to query the GWENT API and extract a list of _source dicts."""
        resp = httpx.get(f"{self.BASE_URL}{self.SEARCH_PATH}", params=params, timeout=self._timeout)
        resp.raise_for_status()
        payload = resp.json() or []
        return [item.get("_source") for item in payload if item.get("_source")]

    def fetch_deck(self, deck_id) -> GwentGuide:
        url = f"{self.BASE_URL}{self.DECK_GUIDE_PATH}{deck_id}"
        resp = httpx.get(url, timeout=self._timeout)
        resp.raise_for_status()
        data = resp.json()
        if not data:
            raise ValueError("Deck not found")
        # Directly parse the API response into the schema without extra field munging
        return GwentGuide(**data)

    def search_by_availability(self, availability: int) -> List[Dict[str, Any]]:
        """Fetch cards for given availability in a single request.
        Returns a list of "_source" dicts as provided by the API.
        """
        return self._search_sources({"availability": availability})

    def search_by_type(self, card_type: int) -> List[Dict[str, Any]]:
        """Fetch cards for a given type in a single request (e.g., leaders = CardType.LEADER.gwent_number).
        Returns a list of "_source" dicts as provided by the API.
        """
        return self._search_sources({"type": card_type})

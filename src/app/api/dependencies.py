from functools import lru_cache

from src.app.clients.gwent_client import GwentClient
from src.app.domains.cards.service import CardService
from src.app.domains.decks.service import DeckService


@lru_cache
def get_gwent_client() -> GwentClient:
    # Single shared client instance; can be extended to read config
    return GwentClient()


def get_card_service() -> CardService:
    # Inject shared client
    return CardService(client=get_gwent_client())


def get_deck_service() -> DeckService:
    # Inject shared client and a card service that uses the same client
    card_service = get_card_service()
    return DeckService(client=get_gwent_client(), card_service=card_service)

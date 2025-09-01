from app.clients.gwent_client import GwentClient


def get_original_card_by_id(card_id: int):
    client = GwentClient()
    return client.get_card_source(card_id)

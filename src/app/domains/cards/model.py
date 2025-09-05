from typing import List, Dict

from pydantic import BaseModel

class TranslationEmbeddedModel(BaseModel):
    tooltip: str
    fluff: str

class CardModel(BaseModel):
    crafting_cost: int
    keywords: List[str]
    provisions_cost: int
    availability: str
    categories: List[str]
    primary_category: str
    type: str
    secondary_factions: List[str] = []
    armour: int
    translations: Dict[str, TranslationEmbeddedModel]
    card_group: str
    faction: str
    name: str
    id: int
    power: int
    rarity: str
    connected_cards: Dict[int, str] = {}
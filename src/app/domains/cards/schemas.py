from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class ImagePath(BaseModel):
    small: str
    big: str


class TranslationEntry(BaseModel):
    name: str
    tooltip: Optional[str] = None
    categories: Optional[List[str]] = None
    fluff: Optional[str] = None


class ConnectedSource(BaseModel):
    id: int
    translations: Dict[str, TranslationEntry]


class ConnectedCard(BaseModel):
    index: str = Field(alias="_index")
    type: str = Field(alias="_type")
    id: str = Field(alias="_id")
    score: float = Field(alias="_score")
    source: ConnectedSource = Field(alias="_source")


class CardSource(BaseModel):
    crafting_cost: int
    keywords: List[str]
    provisions_cost: int
    availability: int
    category_names: List[int]
    type: int
    primary_category_id: Optional[int] = None
    secondary_factions: List[int] = []
    armour: int
    translations: Dict[str, TranslationEntry]
    card_group: int
    faction: int
    preview_img_path: ImagePath
    name: str
    slot_img_path: ImagePath
    id: int
    power: int
    rarity: int
    connected_cards: List[ConnectedCard] = []


class CardSearchResult(BaseModel):
    index: str = Field(alias="_index")
    type: str = Field(alias="_type")
    id: str = Field(alias="_id")
    score: str = Field(alias="_score")
    source: CardSource = Field(alias="_source")


class RefreshSummary(BaseModel):
    processed: int
    availability: Dict[str, int]

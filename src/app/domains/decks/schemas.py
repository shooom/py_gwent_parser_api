from typing import List, Optional

from pydantic import BaseModel, Field

from src.app.domains.cards.model import CardModel


class ImportDeckRequest(BaseModel):
    guide_id: int = Field(description="Put any existed guide id here")


class Faction(BaseModel):
    gwent_name: str = Field(alias="slug")


class DeckPartWithId(BaseModel):
    id: int


class GwentDeck(BaseModel):
    faction: Faction
    leader: DeckPartWithId
    stratagem: DeckPartWithId
    cards: List[int] = Field(alias="srcCardTemplates")


class GwentGuide(BaseModel):
    guide_id: int = Field(alias="id")
    name: str
    deck: GwentDeck
    invalid: bool = False


class DeckResponse(BaseModel):
    id: Optional[int] = None
    name: str
    faction: str
    leader: CardModel
    stratagem: CardModel
    cards: List[CardModel]

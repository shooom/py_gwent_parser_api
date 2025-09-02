from typing import List, Optional

from pydantic import BaseModel, Field


class DeckModel(BaseModel):
    id: Optional[int] = None
    name: str = Field(description="The name of the deck", min_length=1, max_length=100)
    faction: str = Field(description="Deck faction; must be one of Faction slugs", min_length=1)
    leader_id: int = Field(description="Leader card id", ge=1)
    stratagem_id: int = Field(description="Stratagem card id", ge=2)
    card_ids: List[int] = Field(default_factory=list)

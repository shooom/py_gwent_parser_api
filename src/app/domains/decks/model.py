from typing import List, Optional

from pydantic import BaseModel, Field


class DeckModel(BaseModel):
    id: Optional[int] = None
    name: str = Field(description="The name of the deck", min_length=1, max_length=100)
    faction: str = Field(description="Deck faction; must be one of Faction enums")
    leader_id: int = Field(description="Leader card id (card_type == leader)", ge=1)
    stratagem_id: int = Field(description="Stratagem card id (card_type == tactic)", ge=1)
    card_ids: List[int] = Field(default_factory=list, description="List of card ids (no leader or tactic cards)")

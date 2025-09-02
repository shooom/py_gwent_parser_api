from typing import Dict

from pydantic import BaseModel


class RefreshSummary(BaseModel):
    processed: int
    availability: Dict[str, int]

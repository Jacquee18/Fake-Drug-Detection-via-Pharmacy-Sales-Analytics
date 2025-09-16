from pydantic import BaseModel
from typing import List, Optional

class AnomalyResponse(BaseModel):
    id: int
    entity_type: str
    entity_name: str
    flagged: bool
    reason: Optional[str]

class FlaggedEntity(BaseModel):
    id: int
    name: str
    type: str
    flagged: bool
    timestamp: str

class AnomalyListResponse(BaseModel):
    anomalies: List[AnomalyResponse]
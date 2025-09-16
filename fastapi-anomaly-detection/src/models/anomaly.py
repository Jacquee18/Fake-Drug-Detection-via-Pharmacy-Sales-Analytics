from pydantic import BaseModel
from typing import List, Optional
from enum import Enum

class EntityType(str, Enum):
    PHARMACY = 'pharmacy'
    SUPPLIER = 'supplier'
    BRAND = 'brand'

class Anomaly(BaseModel):
    id: int
    entity_type: EntityType
    entity_name: str
    reason: str
    severity: str  # e.g., 'low', 'medium', 'high'
    timestamp: str  # ISO format date-time
    details: Optional[str] = None

class AnomalyList(BaseModel):
    anomalies: List[Anomaly]
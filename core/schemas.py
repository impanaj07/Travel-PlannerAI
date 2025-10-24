from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class Preferences(BaseModel):
    city: str | None = None
    days: int | None = None
    budget: str | None = None
    interests: List[str] = Field(default_factory=list)
    start_date: Optional[str] = None
    origin_city: Optional[str] = None

class PlanResponse(BaseModel):
    preferences: Dict[str, Any]
    transport: str
    accommodation: str
    activities: str
    itinerary: str

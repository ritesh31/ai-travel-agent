from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any

class TripRequest(BaseModel):
  passengers: int = Field(..., ge=1, le=20)
  from_location: str
  to_location: str
  start_date: str
  end_date: str
  budget: float = Field(..., gt=0)

class TripResponse(BaseModel):
  summary: str
  structured_data: Dict[str, Any]
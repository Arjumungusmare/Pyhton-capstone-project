from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class Kudos(BaseModel):
    id: Optional[int] = None
    giver_id: int
    receiver_id: int
    message: str 
    tags: List[str] 
    week_key: str
    status: str = "visible"
    hidden_reason: Optional[str] = None
    created_at: Optional[datetime] = None
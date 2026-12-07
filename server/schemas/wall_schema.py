from pydantic import BaseModel
from datetime import datetime


class WallKudosResponse(BaseModel):
    id: int
    giver_name: str
    receiver_name: str
    message: str
    tags: list[str]
    created_at: datetime
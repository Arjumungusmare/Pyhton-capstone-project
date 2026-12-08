from pydantic import BaseModel
from datetime import datetime


class WallKudosResponse(BaseModel):
    id: int
    giver_name: str
    receiver_name: str
    message: str
    tags: list[str]
    created_at: datetime
    reaction_counts: dict[str, int]


class WallListResponse(BaseModel):
    kudos: list[WallKudosResponse]
    total: int
    page: int
    page_size: int
from pydantic import BaseModel
from datetime import datetime


class ProfileKudosResponse(BaseModel):
    id: int
    giver_name: str
    message: str
    tags: list[str]
    created_at: datetime


class ProfileResponse(BaseModel):
    user_id: int
    name: str
    campus: str
    total_received: int
    total_given: int
    kudos_received_by_tag: dict[str, int]
    current_streak_weeks: int
    last_5_received: list[ProfileKudosResponse]


class ProfileUpdate(BaseModel):
    name: str | None = None
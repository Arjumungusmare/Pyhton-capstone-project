from pydantic import BaseModel
from typing import Literal


class LeaderboardResponse(BaseModel):
    user_id: int
    name: str
    campus: str
    total_points: float
    rank: int
    total_givers: int


class LeaderboardListResponse(BaseModel):
    type: Literal["received", "given"]
    leaderboard: list[LeaderboardResponse]
from pydantic import BaseModel

class LeaderboardResponse(BaseModel):
    user_id: int 
    name: str
    campus: str
    total_points: int
    rank : int
    total_givers:int

class LeaderboardListResponse(BaseModel):
    leaderboard:list[LeaderboardResponse]

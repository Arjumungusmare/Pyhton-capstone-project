from pydantic import BaseModel
from typing import Literal

class KudosCreate(BaseModel):
    receiver_id: int
    message: str 
    tag_ids: list[int] 

    #schema for returning kuddu details 
class KudosResponse(BaseModel):
        id: int
        giver_id: int
        receiver_id: int
        message: str
        week_key: str
        status: str
    
class KudosBudgetResponse(BaseModel):
        total_budget: int = 5
        used: int
        remaining: int
        week_key: str
        resets_at: str

class ReactionCreate(BaseModel):
        kind: Literal["clap", "fire", "bulb", "heart"]


class ReactionResponse(BaseModel):
        kudos_id: int
        kind: Literal["clap", "fire", "bulb","heart"]
        message: str


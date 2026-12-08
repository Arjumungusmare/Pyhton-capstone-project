from pydantic import BaseModel
class ProfileResponse(BaseModel):
    user_id:int
    name:str
    email:str
    campus:str
    bio:str
    total_received:int
    total_given:int


class ProfileUpdate(BaseModel):
    name:str
    bio:str
    
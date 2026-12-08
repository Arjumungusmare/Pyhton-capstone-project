from fastapi import FastAPI

from app.database import Base, engine

from models.user import User
from models.kudos import Kudos


app = FastAPI(
    title="Kudos Wall API",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }
    
@app.post("/cheack")
def check_check(string):
    return{
        "status":"429"
    }
# check_check()
    
    

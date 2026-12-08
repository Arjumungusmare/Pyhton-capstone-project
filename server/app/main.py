
from fastapi import FastAPI
from routes.auth_routes import router as auth_router
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

from models.user import User
from models.kudos import Kudos


app = FastAPI(
    title="Kudos Wall API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/api/auth")


@app.get("/")
def home():
    return {"message": "Auth API is running"}


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }

<<<<<<< HEAD

@app.post("/cheack")
def check_check(string):
    return {
        "status": "429"
    }
=======
from routes.moderation_routes import router as moderation_router
app.include_router(moderation_router)
>>>>>>> 43ab6758b19537d5ed61620d1871f7fc48544421

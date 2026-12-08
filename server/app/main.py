
from fastapi import FastAPI
<<<<<<< HEAD
from server.routes import wall_routes
from server.routes import leaderboard_routes
from server.routes import profile_routes
=======
from routes.auth_routes import router as auth_router
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

from models.user import User
from models.kudos import Kudos

>>>>>>> origin/kumkum

app = FastAPI(
    title="Kudos Wall API",
    version="1.0.0"
)
<<<<<<< HEAD
app.include_router(wall_routes.router)
app.include_router(leaderboard_routes.router)
app.include_router(profile_routes.router)
=======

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

>>>>>>> origin/kumkum

@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }

<<<<<<< HEAD
# from server.routes.moderation_routes import router as moderation_router
# app.include_router(moderation_router)
=======

@app.post("/cheack")
def check_check(string):
    return {
        "status": "429"
    }
>>>>>>> origin/kumkum

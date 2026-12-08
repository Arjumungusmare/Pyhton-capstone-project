
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes.auth_routes import router as auth_router
from routes.kudos_routes import router as kudos_router

from app.database import Base, engine

from models.user import User
from models.kudos import Kudos


app = FastAPI(
    title="Kudos Wall API",
    version="1.0.0"
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
app.include_router(auth_router, prefix="/api/auth")
app.include_router(kudos_router, prefix="/api")


@app.get("/")
def home():
    return {"message": "Kudos API is running"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/cheack")
def check_check(string: str):
    return {"status": "429"}

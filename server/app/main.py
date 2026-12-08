from fastapi import FastAPI
from routes.auth_routes import router as auth_router

app = FastAPI(
    title="Kudos Wall API"
)

app.include_router(auth_router, prefix="/api/auth")


@app.get("/")
def home():
    return {"message": "Auth API is running"}


@app.get("/health")
def health():
    return {
        "status": "ok"
    }

from routes.moderation_routes import router as moderation_router
app.include_router(moderation_router)
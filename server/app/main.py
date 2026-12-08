from fastapi import FastAPI
from server.routes import wall_routes
from server.routes import leaderboard_routes
from server.routes import profile_routes

app = FastAPI(
    title="Kudos Wall API"
)
app.include_router(wall_routes.router)
app.include_router(leaderboard_routes.router)
app.include_router(profile_routes.router)

@app.get("/health")
def health():
    return {
        "status": "ok"
    }

# from server.routes.moderation_routes import router as moderation_router
# app.include_router(moderation_router)
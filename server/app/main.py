from fastapi import FastAPI


app = FastAPI(
    title="Kudos Wall API"
)


@app.get("/health")
def health():
    return {
        "status": "ok"
    }

from routes.moderation_routes import router as moderation_router
app.include_router(moderation_router)
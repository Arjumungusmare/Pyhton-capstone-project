from fastapi import FastAPI


app = FastAPI(
    title="Kudos Wall API"
)


@app.get("/health")
def health():
    return {
        "status": "ok"
    }
from fastapi import FastAPI

app = FastAPI(title="LA ROULETTE API", version="0.1.0")


@app.get("/")
def root() -> dict:
    return {
        "store": "LA ROULETTE",
        "tagline": "Every kit. Every club. One turn.",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}
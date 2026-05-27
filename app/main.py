from fastapi import FastAPI

from app.routes.audio import router

app = FastAPI(
    title="Audio Transport API"
)

@app.get("/")
def home():
    return {
        "message": "Audio Transport API Running"
    }

app.include_router(router)
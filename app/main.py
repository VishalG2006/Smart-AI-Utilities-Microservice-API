from fastapi import FastAPI

from app.routes.health import router as health_router
from app.routes.text import router as text_router
from app.routes.image import router as image_router


app = FastAPI(
    title="Smart AI Utilities API",
    description="A beginner-friendly REST API for text analysis and image processing.",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Smart AI Utilities API is running"
    }


app.include_router(health_router)
app.include_router(text_router)
app.include_router(image_router)
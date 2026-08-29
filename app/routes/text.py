from fastapi import APIRouter
from app.schemas.text_schema import TextRequest
from app.services.text_service import analyze_text

router = APIRouter()


@router.post("/api/analyze-text")
def analyze_text_endpoint(request: TextRequest):
    result = analyze_text(request.text)

    return result
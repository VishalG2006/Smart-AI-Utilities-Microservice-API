from fastapi import APIRouter, UploadFile, File, HTTPException
from PIL import UnidentifiedImageError

from app.services.image_service import process_image


router = APIRouter()


@router.post("/api/process-image")
async def process_image_endpoint(
    file: UploadFile = File(...)
):
    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No file uploaded"
        )

    try:
        result = process_image(
            file.file,
            file.filename
        )

        return result

    except UnidentifiedImageError:
        raise HTTPException(
            status_code=400,
            detail="The uploaded file is not a valid image"
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Image processing failed: {str(e)}"
        )

    finally:
        await file.close()
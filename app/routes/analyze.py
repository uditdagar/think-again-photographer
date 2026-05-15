from fastapi import APIRouter, UploadFile, File, Form
from app.services.vision_service import analyze_image

router = APIRouter()

@router.post("/analyze")
async def analyze(
    file: UploadFile = File(...),
    mode: str = Form(...)
):
    image_bytes = await file.read()
    result = analyze_image(image_bytes, mode)
    return result
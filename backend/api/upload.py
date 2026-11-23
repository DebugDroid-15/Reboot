from fastapi import APIRouter, UploadFile, File

router = APIRouter(prefix="/api/upload", tags=["upload"])

@router.post("/image")
async def upload_image(file: UploadFile = File(...)):
    """
    Endpoint for uploading PCB images.
    """
    return {"filename": file.filename, "status": "uploaded successfully"}

from fastapi import APIRouter, UploadFile, File, HTTPException
from pathlib import Path
import shutil

from app.Services.ingestion import process_document

router = APIRouter()

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)


def save_file(file: UploadFile):
    file_path = UPLOAD_DIR / file.filename

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return file_path


@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    allowed_extensions = [".pdf", ".txt", ".docx"]

    ext = Path(file.filename).suffix.lower()

    if ext not in allowed_extensions:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, TXT and DOCX files are allowed"
        )

    # 1. Save file
    file_path = save_file(file)

    # 2.AUTO PROCESS PIPELINE
    chunk_count = process_document(str(file_path))

    return {
        "message": "File uploaded and processed successfully",
        "filename": file.filename,
        "chunks_created": chunk_count
    }
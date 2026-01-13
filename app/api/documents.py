import os
from fastapi import APIRouter, UploadFile, File
from app.rag.document_parser import extract_text_from_pdf
from app.rag.chunker import chunk_text
from app.rag.vector_store import create_and_save_vector_store

router = APIRouter()

UPLOAD_DIR = "data/uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)

    with open(file_path, "wb") as f:
        f.write(await file.read())

    extracted_text = extract_text_from_pdf(file_path)
    chunks = chunk_text(extracted_text)

    create_and_save_vector_store(chunks)

    return {
        "filename": file.filename,
        "total_chunks": len(chunks),
        "vector_db": "created and saved"
    }

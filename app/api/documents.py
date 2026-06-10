from fastapi import APIRouter, UploadFile, File, HTTPException
from app.schemas.payload import IngestResponse
from app.services.rag_service import rag_service

router = APIRouter()


@router.post("/ingest", response_model=IngestResponse)
async def ingest_document(file: UploadFile = File(...)):
    if not file.filename.endswith('.txt'):
        raise HTTPException(status_code=400, detail="Only .txt files are supported")

    content = await file.read()
    chunks_count = rag_service.ingest_text_file(content)

    return IngestResponse(
        status="success",
        chunks_saved=chunks_count
    )
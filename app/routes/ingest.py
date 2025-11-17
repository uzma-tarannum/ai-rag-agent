from fastapi import APIRouter, UploadFile, File
from app.services.ingestions import ingest_document
 
router = APIRouter(prefix="/ingest", tags=["Ingestion"])
 
@router.post("/")
async def upload(file: UploadFile = File(...)):
    chunks = ingest_document(file.file, file.filename)
    return {"status": "success", "chunks": chunks}
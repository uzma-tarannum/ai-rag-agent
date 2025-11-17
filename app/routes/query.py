from fastapi import APIRouter
from app.models.schemas import QueryRequest
from app.services.rag import rag_query
 
router = APIRouter(prefix="/query", tags=["RAG"])
 
@router.post("/")
async def query(req: QueryRequest):
    answer, sources = rag_query(req.question)
    return {"answer": answer, "sources": sources}
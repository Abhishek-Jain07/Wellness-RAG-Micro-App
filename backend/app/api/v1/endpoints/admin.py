
from fastapi import APIRouter, HTTPException, BackgroundTasks
from app.services.vector_store import vector_store
from pydantic import BaseModel

router = APIRouter()

class TextIngestRequest(BaseModel):
    text: str
    source: str = "manual"
    title: str = "Manual Entry"

@router.post("/ingest")
async def ingest_knowledge(request: TextIngestRequest):
    count = await vector_store.ingest_text(request.text, request.source, request.title)
    return {"status": "success", "chunks_ingested": count}

@router.get("/status")
def get_status():
    return {
        "status": "ok", 
        "index_loaded": True, 
        "total_documents": vector_store.index.ntotal
    }

from fastapi import APIRouter, Depends, HTTPException, UploadFile, File
from pydantic import BaseModel
from typing import List, Optional
from services.rag_service import get_answer_from_knowledge_base

router = APIRouter(prefix="/chat", tags=["chat"])

class QueryRequest(BaseModel):
    items: str

class QueryResponse(BaseModel):
    answer: str
    sources: List[str]

@router.post("/query", response_model=QueryResponse)
async def query_knowledge_base(request: QueryRequest):
    try:
        answer, sources = get_answer_from_knowledge_base(request.items)
        return {"answer": answer, "sources": sources}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    # Mock file upload handler
    return {"filename": file.filename, "status": "uploaded"}

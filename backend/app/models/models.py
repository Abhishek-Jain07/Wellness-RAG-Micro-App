
from pydantic import BaseModel
from typing import List, Optional, Dict

class QueryRequest(BaseModel):
    user_id: Optional[str] = None
    question: str

class SafetyInfo(BaseModel):
    is_safe: bool
    reasons: List[str] = []

class QueryResponse(BaseModel):
    answer: str
    sources: List[str] = []
    safety: SafetyInfo

class IngestRequest(BaseModel):
    admin_key: Optional[str] = None # simple protection
